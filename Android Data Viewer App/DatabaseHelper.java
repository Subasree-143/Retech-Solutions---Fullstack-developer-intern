package com.example.dataviewer;

import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;

import java.util.ArrayList;

public class DatabaseHelper extends SQLiteOpenHelper {

    private static final String DB_NAME = "data.db";
    private static final String TABLE_NAME = "records";

    public DatabaseHelper(Context context) {
        super(context, DB_NAME, null, 1);
    }

    @Override
    public void onCreate(SQLiteDatabase db) {
        db.execSQL("CREATE TABLE records (id INTEGER, name TEXT, age INTEGER, salary REAL)");

        db.execSQL("INSERT INTO records VALUES (1,'John',28,50000)");
        db.execSQL("INSERT INTO records VALUES (2,'Jane',35,65000)");
        db.execSQL("INSERT INTO records VALUES (3,'Mike',40,70000)");
    }

    @Override
    public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {}

    public ArrayList<DataModel> getAllData() {
        ArrayList<DataModel> list = new ArrayList<>();

        SQLiteDatabase db = this.getReadableDatabase();
        Cursor cursor = db.rawQuery("SELECT * FROM records", null);

        if (cursor.moveToFirst()) {
            do {
                list.add(new DataModel(
                        cursor.getInt(0),
                        cursor.getString(1),
                        cursor.getInt(2),
                        cursor.getDouble(3)
                ));
            } while (cursor.moveToNext());
        }

        cursor.close();
        return list;
    }
}