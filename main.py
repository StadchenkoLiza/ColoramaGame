import colorama
colorama.init(True)
black = colorama.Fore.BLACK
red = colorama.Fore.RED
green = colorama.Fore.GREEN 
blue = colorama.Fore.BLUE

answer1=input(f"{black} ви опинились в кімнаті (1-розглянути кімнату,2-не чого не робити)")
while answer1 != "1" and answer1 != "2":
    print(f"{blue} такого немає")
    answer1=input(f"{black} ви опинились в кімнаті (1-розглянути кімнату,2-не чого не робити)")
if answer1=="1":
    print(f"{green} ви розглянули кімнату і знайшли ключ від двері")
    answer2=input(f"{black} що ви зробите з ключем?(1-відкриєте двері,2-зламаєте ключ)")
    while answer2 != "1" and answer2 != "2":
        print(f"{blue} такого немає")
        answer2=input(f"{black} що ви зробите з ключем?(1-відкриєте двері,2-зламаєте ключ)")
    if answer2=="1":
        print(f"{green} ви відкрили двері, зайшли в іншу кімнату та знайшли карту")
        answer3=input(f"{black} що ви зробите з картою? (1-порвите,2-розгляните карту)")
        while answer3 != "1" and answer3 != "2":
            print(f"{blue} такого немає")
            answer3=input(f"{black} що ви зробите з картою? (1-порвите,2-розгляните карту)")
        if answer3=="1":
            print(f"{red} ви порвали карту game over")
        elif answer3=="2":
            print(f"{green} ви розглянули карту та на карті побачили скриньку")
            answer4=input(f"{black} що ви почните  робити?(1-нечого,2-будете шукати скриньку в кімнаті)")
            while answer4 != "1" and answer4 != "2":
                print(f"{blue} такого немає")
                answer4=input(f"{black} що ви почните  робити?(1-нечого,2-будете шукати скриньку в кімнаті)")
            if answer4=="1":
                print(f"{red} ви нечого не зробили game over")
            elif answer4=="2":
                print(f"{green} ви шукали шукали та побачили скриньку")
                answer5=input(f"{black} що зробите з скринькою? (1-подивитись в скриньку,2-викинете)")
                while answer5 != "1" and answer5 != "2":
                    print(f"{blue} такого немає")
                    answer5=input(f"{black} що зробите з скринькою? (1-подивитись в скриньку,2-викинете)")
                if answer5=="1":
                    print(f"{green} ви подивилися в скриньку а там була записка")
                    answer6=input(f"{black} що ви зробите з запискою?(1-прочитаєте що там було,2-розірвете)")
                    while answer6 != "1" and answer6 != "2":
                        print(f"{blue} такого немає")
                        answer6=input(f"{black} що ви зробите з запискою?(1-прочитаєте що там було,2-розірвете)")
                    if answer6=="1":
                        print(f"{green} ви прочитали записку та дізнались що вам треба знайти ключ за картинами")
                        answer7=input(f"{black} ваші дії? (1-будете розгортати всі картини,2-проігнорируйте) ")
                        while answer7 != "1" and answer7 != "2":
                            print(f"{blue} такого немає")
                            answer7=input(f"{black} ваші дії? (1-будете розгортати всі картини,2-проігнорируйте) ")
                        if answer7=="1":
                            print(f"{green} ви розгорнули всі картини,знайшли ключ та пішли в іншу кімнату ( в коридор)")
                            answer8=input(f"{black} ви пішли в коридор що почните робити? (1-роздивлятись коридор,2-лягти поспати)")
                            while answer8 != "1" and answer8 != "2":
                                print(f"{blue} такого немає")
                                answer8=input(f"{black} ви пішли в коридор що почните робити? (1-роздивлятись коридор,2-лягти поспати)")
                            if answer8=="1":
                                print(f"{green} ви почали роздивлятися коридор та побачили шафу")
                                answer9=input(f"{black} що ви зробите? (1-будете бігати по кориду,2-підійдете до шафи і почните її обшуковати)")
                                while answer9 != "1" and answer9 != "2":
                                    print(f"{blue} такого немає")
                                    answer9=input(f"{black} що ви зробите? (1-будете бігати по кориду,2-підійдете до шафи і почните її обшуковати)")
                                if answer9=="1":
                                    print(f"{red} ви почали бігати по коридору та впали ви програли")
                                elif answer9=="2":
                                    print(f"{green} ви підішли до шафи і почали обшуковати та знайшли малюнок")
                                    answer10=input(f"{black} що ви будете робити з малюнком? (1-розгляните малюнок,2-проігнорируйте)")
                                    while answer10 != "1" and answer10 != "2":
                                        print(f"{blue} такого немає")
                                        answer10=input(f"{black} що ви будете робити з малюнком? (1-розгляните малюнок,2-проігнорируйте)")
                                    if answer10=="1":
                                        print(f"{green} ви розглянули малюнок а там була намальована дверь")
                                        answer11=input(f"{black} ваші дії?(1-пійдете гуляти по коридору,2-будете шукати цю дверь)")
                                        while answer11 != "1" and answer11 != "2":
                                            print(f"{blue} такого немає")
                                            answer11=input(f"{black} ваші дії?(1-пійдете гуляти по коридору,2-будете шукати цю дверь)")
                                        if answer11=="1":
                                            print(f"{red} ви пішли далі та провалилися в яму ви програли")
                                        elif answer11=="2":
                                            print(f"{green} ви пішли шукати дверь,знайшли дверь та зайшли на кухню")
                                            answer12=input(f"{black} ви зайшли на кухню що почните робити? (1-почните обшуковати кухню,2-будете розгромлювати кухню)")
                                            while answer12 != "1" and answer12 != "2":
                                                print(f"{blue} такого немає")
                                                answer12=input(f"{black} ви зайшли на кухню що почните робити? (1-почните обшуковати кухню,2-будете розгромлювати кухню)")
                                            if answer12=="1":
                                                print(f"{green} ви почали обшуковати кухню та знайшли ключі")
                                                answer13=input(f"{black} що будете робити з ключами? (1-підбирати правильний ключ,2-викинете ключі в сміття)")
                                                while answer13 != "1" and answer13 != "2":
                                                    print(f"{blue} такого немає")
                                                    answer13=input(f"{black} що будете робити з ключами? (1-підбирати правильний ключ,2-викинете ключі в сміття)")
                                                if answer13=="1":
                                                    print(f"{green} ви підібрали правильний ключ,зайшли в другу темну кімнату та на порозі лежав фонарик")
                                                    answer14=input(f"{black} ваші дії (1-зламати фонарик,2-включити фонарик та роздивитися темну кімнату)")
                                                    while answer14 != "1" and answer14 != "2":
                                                        print(f"{blue} такого немає")
                                                        answer14=input(f"{black} ваші дії (1-зламати фонарик,2-включити фонарик та роздивитися темну кімнату)")
                                                    if answer14=="1":
                                                        print(f"{red} ви зламали фонарик та програли")
                                                    elif answer14=="2":
                                                        print(f"{green} ви включили фонарик та почали роздивлятися кімнату і знайшли написану загадку на стіні")
                                                        answer15=input(f"{black} що зробите з загадкою? (1-нечого не робити,2-відгадати загадку)")
                                                        while answer15 != "1" and answer15 != "2":
                                                            print(f"{blue} такого немає")
                                                            answer15=input(f"{black} що зробите з загадкою? (1-нечого не робити,2-відгадати загадку)")
                                                        if answer15=="1":
                                                            print(f"{red} ви нечого не зробили та програли")
                                                        elif answer15=="2":
                                                            print(f"{green} ви відгадали загадку та відкрилась дверь в нову світлу кімнату")
                                                            answer16 = input(f"{black} що ви зробите? (1-розглянути кімнату,2-будете бігати по кімнаті) ")
                                                            while answer16 != "1" and answer16 != "2":
                                                                print(f"{blue} такого немає")
                                                                answer16 = input(f"{black} що ви зробите? (1-розглянути кімнату,2-будете бігати по кімнаті) ")
                                                            if answer16 =="1":
                                                                print(f"{green} ви розглянули кімнату та знайшли чорні сліди ")
                                                                answer17=input(f"{black} що ви зробите з слідами? (1-нечого,2-будете іти по слідам)")
                                                                while answer17 != "1" and answer17 != "2":
                                                                    print(f"{blue} такого немає")
                                                                    answer17=input(f"{black} що ви зробите з слідами? (1-нечого,2-будете іти по слідам)")
                                                                if answer17 =="1":
                                                                    print(f"{red} ви нечого не зробили та програли")
                                                                elif answer17=="2":
                                                                    print(f"{green} ви пішли по слідам там була остання дверь")
                                                                    answer18=input(f"{black} що зробите? (1-відкриєте дверь та подивитися що там,2-проігноруєте)")
                                                                    while answer18 != "1" and answer18 != "2":
                                                                        print(f"{blue} такого немає")
                                                                        answer18=input(f"{black} що зробите? (1-відкриєте дверь та подивитися що там,2-проігноруєте)")
                                                                    if answer18=="1":
                                                                        print(f"{green} ВІТАЮ ВИ ВИГРАЛИ")
                                                                    elif answer18=="2":
                                                                        print(f"{red} ви програли")
                                                                    else:
                                                                        print(f"{blue} такого немає")
                                                                        print(f"{blue} game over")
                                                                else:
                                                                    print(f"{blue} такого немає")
                                                                    print(f"{blue} game over")
                                                            elif answer16=="2":
                                                                print(f"{red} ви почали бігати по кімнаті та вдарилися головою ви програли")
                                                            else:
                                                                print(f"{blue} такого немає")
                                                                print(f"{blue} game over")
                                                        else:
                                                            print(f"{blue} такого немає")
                                                            print(f"{blue} game over")
                                                    else:
                                                        print(f"{blue} такого немає")
                                                        print(f"{blue} game over")
                                                elif answer13=="2":
                                                    print(f"{red} ви викинули ключі в сміття та не дізнались що буде далі ви програли")
                                                else:
                                                    print(f"{blue} такого немає")
                                                    print(f"{blue} game over")
                                            elif answer12=="2":
                                                print(f"{red} ви все зломали та програли")
                                            else:
                                                print(f"{blue} такого немає")
                                                print(f"{blue} game over")
                                        else:
                                            print(f"{blue} такого немає") 
                                            print(f"{blue} game over")
                                    elif answer10=="2": 
                                        print(f"{red} ви проігнорували та не дізнались що робити ви програли")
                                    else:
                                        print(f"{blue} такого немає")
                                        print(f"{blue} game over")
                                else:
                                    print(f"{blue} такого немає")
                                    print(f"{blue} game over")
                            elif answer8=="2":
                                print(f"{red} ви проспали та програли")
                            else: 
                                print(f"{blue} такого немає")
                                print(f"{blue} game over")
                        elif answer7=="2":
                            print(f"{red} ви проігнорували та не зайшли в іншу кімнату (коридор) ви програли")
                        else:
                            print(f"{blue} такого немає")
                            print(f"{blue} game over")
                    elif answer6=="2":
                        print(f"{red} ви розірвали записку та нечого не дізналися")
                    else:
                        print(f"{blue} такого немає")
                        print(f"{blue} game over")
                elif answer5=="2":
                    print(f"{red} ви викинули скриньку та програли")
                else:
                    print(f"{blue} такого немає")
                    print(f"{blue} game over")
            else:
                print(f"{blue} такого немає")
                print(f"{blue} game over")
        else:
            print(f"{blue} такого немає")
            print(f"{blue} game over")
    elif answer2=="2":
        print(f"{red} ви зламали ключ та програли")
    else: 
        print(f"{blue} такого немає")
        print(f"{blue} game over")
elif answer1=="2":
    print(f"{red} ви не чого не робили ви програли")
else:
    print(f"{blue}такого не має")
    print(f"{blue} game over")


