# مكتبة readerwriterlock للغة APL

مكتبة readerwriterlock للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `readerwriterlock`.

## التثبيت

```
عمار مكتبة تحميل readerwriterlock
```

أو من داخل مشروعك:

```apl
استورد readerwriterlock
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `readerwriterlock`، فلازم تكون متسطبة:

```
pip install readerwriterlock
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 60، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريديروريتيرلوك_رولوك_RW_قفل_اقرأ` | `readerwriterlock.rwlock.RWLockRead` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_D` | `readerwriterlock.rwlock.RWLockReadD` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_D_جين_رلوك` | `readerwriterlock.rwlock.RWLockReadD.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_D_جين_ولوك` | `readerwriterlock.rwlock.RWLockReadD.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_جين_رلوك` | `readerwriterlock.rwlock.RWLockRead.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_جين_ولوك` | `readerwriterlock.rwlock.RWLockRead.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اكتب` | `readerwriterlock.rwlock.RWLockWrite` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اكتب_D` | `readerwriterlock.rwlock.RWLockWriteD` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اكتب_D_جين_رلوك` | `readerwriterlock.rwlock.RWLockWriteD.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اكتب_D_جين_ولوك` | `readerwriterlock.rwlock.RWLockWriteD.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اكتب_جين_رلوك` | `readerwriterlock.rwlock.RWLockWrite.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_اكتب_جين_ولوك` | `readerwriterlock.rwlock.RWLockWrite.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_فير` | `readerwriterlock.rwlock.RWLockFair` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_فير_D` | `readerwriterlock.rwlock.RWLockFairD` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_فير_D_جين_رلوك` | `readerwriterlock.rwlock.RWLockFairD.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_فير_D_جين_ولوك` | `readerwriterlock.rwlock.RWLockFairD.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_فير_جين_رلوك` | `readerwriterlock.rwlock.RWLockFair.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_قفل_فير_جين_ولوك` | `readerwriterlock.rwlock.RWLockFair.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_لوكابل` | `readerwriterlock.rwlock.RWLockable` | دالة |
| `ريديروريتيرلوك_رولوك_RW_لوكابل_D` | `readerwriterlock.rwlock.RWLockableD` | دالة |
| `ريديروريتيرلوك_رولوك_RW_لوكابل_D_جين_رلوك` | `readerwriterlock.rwlock.RWLockableD.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_لوكابل_D_جين_ولوك` | `readerwriterlock.rwlock.RWLockableD.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_لوكابل_جين_رلوك` | `readerwriterlock.rwlock.RWLockable.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_RW_لوكابل_جين_ولوك` | `readerwriterlock.rwlock.RWLockable.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ` | `readerwriterlock.rwlock_async.RWLockRead` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_D` | `readerwriterlock.rwlock_async.RWLockReadD` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_D_جين_رلوك` | `readerwriterlock.rwlock_async.RWLockReadD.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_D_جين_ولوك` | `readerwriterlock.rwlock_async.RWLockReadD.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_جين_رلوك` | `readerwriterlock.rwlock_async.RWLockRead.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_جين_ولوك` | `readerwriterlock.rwlock_async.RWLockRead.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب` | `readerwriterlock.rwlock_async.RWLockWrite` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_D` | `readerwriterlock.rwlock_async.RWLockWriteD` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_D_جين_رلوك` | `readerwriterlock.rwlock_async.RWLockWriteD.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_D_جين_ولوك` | `readerwriterlock.rwlock_async.RWLockWriteD.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_جين_رلوك` | `readerwriterlock.rwlock_async.RWLockWrite.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_جين_ولوك` | `readerwriterlock.rwlock_async.RWLockWrite.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير` | `readerwriterlock.rwlock_async.RWLockFair` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_D` | `readerwriterlock.rwlock_async.RWLockFairD` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_D_جين_رلوك` | `readerwriterlock.rwlock_async.RWLockFairD.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_D_جين_ولوك` | `readerwriterlock.rwlock_async.RWLockFairD.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_جين_رلوك` | `readerwriterlock.rwlock_async.RWLockFair.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_جين_ولوك` | `readerwriterlock.rwlock_async.RWLockFair.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل` | `readerwriterlock.rwlock_async.RWLockable` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_D` | `readerwriterlock.rwlock_async.RWLockableD` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_D_جين_رلوك` | `readerwriterlock.rwlock_async.RWLockableD.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_D_جين_ولوك` | `readerwriterlock.rwlock_async.RWLockableD.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_جين_رلوك` | `readerwriterlock.rwlock_async.RWLockable.gen_rlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_جين_ولوك` | `readerwriterlock.rwlock_async.RWLockable.gen_wlock` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_لوكابل` | `readerwriterlock.rwlock_async.Lockable` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_لوكابل_D` | `readerwriterlock.rwlock_async.LockableD` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_لوكابل_D_دونجراد` | `readerwriterlock.rwlock_async.LockableD.downgrade` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_لوكابل_اكوير` | `readerwriterlock.rwlock_async.Lockable.acquire` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_لوكابل_ريليس` | `readerwriterlock.rwlock_async.Lockable.release` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_لوكابل_لوكيد` | `readerwriterlock.rwlock_async.Lockable.locked` | دالة |
| `ريديروريتيرلوك_رولوك_لوكابل` | `readerwriterlock.rwlock.Lockable` | دالة |
| `ريديروريتيرلوك_رولوك_لوكابل_D` | `readerwriterlock.rwlock.LockableD` | دالة |
| `ريديروريتيرلوك_رولوك_لوكابل_D_دونجراد` | `readerwriterlock.rwlock.LockableD.downgrade` | دالة |
| `ريديروريتيرلوك_رولوك_لوكابل_اكوير` | `readerwriterlock.rwlock.Lockable.acquire` | دالة |
| `ريديروريتيرلوك_رولوك_لوكابل_ريليس` | `readerwriterlock.rwlock.Lockable.release` | دالة |
| `ريديروريتيرلوك_رولوك_لوكابل_لوكيد` | `readerwriterlock.rwlock.Lockable.locked` | دالة |
| `ريديروريتيرلوك_رولوك_اسينك_ريليس_ERR_MSG` | `readerwriterlock.rwlock_async.RELEASE_ERR_MSG` | ثابت |
| `ريديروريتيرلوك_رولوك_ريليس_ERR_MSG` | `readerwriterlock.rwlock.RELEASE_ERR_MSG` | ثابت |
