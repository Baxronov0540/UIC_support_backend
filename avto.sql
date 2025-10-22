create table Yetkazib_beruvchilarim(
    yetkazish_id int not null identity primary key,
    nomi varchar(50),
    telefon varchar(20),
    manzil varchar(30)
);

create table Mashinalar(
    mashina_id int not null identity primary key,
    model varchar(50),
    rang nvarchar(30),
    yili int,
    narx decimal(18,2)
);

create table Mijozlar(
    mijoz_id int identity(1,1) primary key,
    ism varchar(30),
    familya varchar(30),
    telefon varchar(30),
    manzil varchar(50)
);

create table Xodimlar(
    xodim_id int identity(1,1) primary key,
    ism varchar(20),
    familya varchar(40),
    lavozim varchar(30),
    telefon nvarchar(20)
);

create table Sotuvlar(
    sotuv_id int identity(1,1) primary key,
    mijoz_id int not null foreign key references Mijozlar(mijoz_id),
    mashina_id int not null foreign key references Mashinalar(mashina_id),
    xodim_id int not null foreign key references Xodimlar(xodim_id),
    sana date,
    summa decimal(18,2)
);

create table Tolovlar(
    tolov_id int identity(1,1) primary key,
    sotuv_id int not null foreign key references Sotuvlar(sotuv_id),
    tolov_turi nvarchar(40),
    summa decimal(18,2)
);

create table Servis_xizmatlari(
    servis_id int identity(1,1) primary key,
    mijoz_id int not null foreign key references Mijozlar(mijoz_id),
    mashina_id int not null foreign key references Mashinalar(mashina_id),
    xizmat_turi varchar(50),
    narx decimal(18,2),
    sana date
);

create table Zaxiradagi_mashinalar(
    zaxira_id int identity(1,1) primary key,
    mashina_id int not null foreign key references Mashinalar(mashina_id),
    yetkazish_id int not null foreign key references Yetkazib_beruvchilarim(yetkazish_id),
    miqdor int not null
);