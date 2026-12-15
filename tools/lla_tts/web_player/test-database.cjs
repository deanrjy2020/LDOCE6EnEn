'use strict';
const {DatabaseSync}=require('node:sqlite');

function database(){
    const sqlite=new DatabaseSync(':memory:');
    return {
        sqlite,
        prepare(sql){
            let args=[];
            return {bind(...input){args=input;return this},
                run(){return sqlite.prepare(sql).run(...args)},
                first(){return sqlite.prepare(sql).get(...args)},
                all(){return {results:sqlite.prepare(sql).all(...args)}}};
        },
        async batch(statements){
            sqlite.exec('BEGIN');
            try {
                for(const stmt of statements)await stmt.run();
                sqlite.exec('COMMIT');
            } catch(e){sqlite.exec('ROLLBACK');throw e}
        }
    };
}

module.exports={database};
