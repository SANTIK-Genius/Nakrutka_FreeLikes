import pickle
import os
import time
import argparse
from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
def start_mining_subs(headless=False):
    def load_cookies():
        driver.get("https://freelikes.online/earn/youtube/ytsub")

        cookie_file_freelikes = 'cookies_freelikes.txt'
        cookiesfreelikes = load_cookies_from_file(cookie_file_freelikes)
        print("гружу куки")
        required_cookies_freelikes = ['hash', 'idstatic', 'PHPSESSID']
        for cookie_name in required_cookies_freelikes:
            if cookie_name not in cookiesfreelikes:
                value = input(f'Введите значение куки {cookie_name} (freelikes.online): ')
                cookiesfreelikes[cookie_name] = value

        for name, value in cookiesfreelikes.items():
            driver.add_cookie({'name': name, 'value': value})
        save_cookies(cookie_file_freelikes, cookiesfreelikes)
        print("freelikes Куки загружены")
        driver.refresh()

    # Функция загрузки куки из файла
    def load_cookies_from_file(cookie_file):
        cookies = {}
        if os.path.exists(cookie_file):
            with open(cookie_file, 'rb') as file:
                cookies = pickle.load(file)
        return cookies

    # Функция сохранения куки в файл
    def save_cookies(cookie_file, cookies):
        with open(cookie_file, 'wb') as file:
            pickle.dump(cookies, file)

    def save_data_to_file(directory):
        with open("firefox_profile.txt", "w") as file:
            file.write(f"Directory: {directory}\n")

    def read_data_from_file():
        if os.path.exists("firefox_profile.txt"):
            with open("firefox_profile.txt", "r") as file:
                lines = file.readlines()
                for line in lines:
                    if line.startswith("Directory: "):
                        directory = line.replace("Directory: ", "").strip()
            return directory
        else:
            return None

    directory = read_data_from_file()

    if not directory:
        directory = input("Введите путь к профилю Firefox: ")
        save_data_to_file(directory)

    options = webdriver.FirefoxOptions()
    options.set_preference("general.useragent.override","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36")
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument(f"--profile={directory}")
    options.set_preference('dom.webdriver.enabled', False)
    if headless:
        options.add_argument('--headless')
    driver = webdriver.Firefox(options=options)

    load_cookies()

    driver.get("https://freelikes.online/earn/youtube/ytsub")

    while True:
        try:
            task = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'do-task')))
            hrefel = task.get_attribute('onclick')
            href = hrefel[hrefel.find('https://'):hrefel.find('&quot;);', hrefel.find('https://'))].replace('")', "")
            driver.get(href)
            try:
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'yt-flexible-actions-view-model-wiz__action'))).click()
                driver.get("https://freelikes.online/earn/youtube/ytsub")
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '// *[contains(concat(" ", @class , " " ), concat( " ", "warning", " " ))]'))).click()
                try:
                    Error = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'alert'))).text
                    balance = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'points2'))).text
                    if '+' in Error:
                        print(f"Успешная подписка на канал! За задание вы получили: {Error}. Баланс: {balance} ❤.")
                    else:
                        task = WebDriverWait(driver, 10).until(EC.presence_of_element_located(
                            (By.XPATH, '//div[@class="task-body"]//a[@class="do-task"]')))
                        hrefel = task.get_attribute('onclick')
                        href = hrefel[hrefel.find('https://'):hrefel.find('&quot;);', hrefel.find('https://'))].replace(
                            '")', "")
                        driver.get(href)
                        try:
                            WebDriverWait(driver, 10).until(EC.presence_of_element_located(
                                (By.CLASS_NAME, 'yt-flexible-actions-view-model-wiz__action'))).click()
                            driver.get("https://freelikes.online/earn/youtube/ytsub")
                            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH,'// *[contains(concat(" ", @class , " " ), concat( " ", "warning", " " ))]'))).click()
                            Error = WebDriverWait(driver, 10).until(
                                EC.presence_of_element_located((By.CLASS_NAME, 'alert'))).text
                            balance = WebDriverWait(driver, 10).until(
                                EC.presence_of_element_located((By.ID, 'points2'))).text
                            if '+' in Error:
                                print(f"Успешная подписка на канал! За задание вы получили: {Error}. Баланс: {balance} ❤.")
                            else:
                                print(f"Ошибка при подписки на канал! Пропускаем задание!")
                                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[contains(concat(" ", @class , " " ), concat( " ", "delete", " " ))]'))).click()
                        except:
                            print("Проблема с подпиской на канал. Пропускаем!")
                            driver.get("https://freelikes.online/earn/youtube/ytsub")
                            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH,'// *[contains(concat(" ", @class , " " ), concat( " ", "delete", " " ))]'))).click()
                except TimeoutException:
                    print("Ошибка получения елемента виджета. В этом нету большой ошибки мы просто не знаем выполнилось ли задание или нет!")
            except:
                print("Проблема с подпиской на канал. Пропускаем!")
                driver.get("https://freelikes.online/earn/youtube/ytsub")
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '// *[contains(concat(" ", @class , " " ), concat( " ", "delete", " " ))]'))).click()
        except TimeoutException:
            print("Задания по подписке закончились! Переходим к лайкам!")
            break
        driver.refresh()
    driver.quit()
def start_mining_likes(headless=False):
    def load_cookies():
        driver.get("https://freelikes.online/earn/youtube/ytlike")

        cookie_file_freelikes = 'cookies_freelikes.txt'
        cookiesfreelikes = load_cookies_from_file(cookie_file_freelikes)

        required_cookies_freelikes = ['hash', 'idstatic', 'PHPSESSID']
        for cookie_name in required_cookies_freelikes:
            if cookie_name not in cookiesfreelikes:
                value = input(f'Введите значение куки {cookie_name} (freelikes.online): ')
                cookiesfreelikes[cookie_name] = value

        for name, value in cookiesfreelikes.items():
            driver.add_cookie({'name': name, 'value': value})
        save_cookies(cookie_file_freelikes, cookiesfreelikes)
        print("freelikes Куки загружены")
        driver.refresh()

    # Функция загрузки куки из файла
    def load_cookies_from_file(cookie_file):
        cookies = {}
        if os.path.exists(cookie_file):
            with open(cookie_file, 'rb') as file:
                cookies = pickle.load(file)
        return cookies

    # Функция сохранения куки в файл
    def save_cookies(cookie_file, cookies):
        with open(cookie_file, 'wb') as file:
            pickle.dump(cookies, file)

    def save_data_to_file(directory):
        with open("firefox_profile.txt", "w") as file:
            file.write(f"Directory: {directory}\n")

    def read_data_from_file():
        if os.path.exists("firefox_profile.txt"):
            with open("firefox_profile.txt", "r") as file:
                lines = file.readlines()
                for line in lines:
                    if line.startswith("Directory: "):
                        directory = line.replace("Directory: ", "").strip()
            return directory
        else:
            return None

    directory = read_data_from_file()

    if not directory:
        directory = input("Введите путь к профилю Firefox: ")
        save_data_to_file(directory)

    options = webdriver.FirefoxOptions()
    options.set_preference("general.useragent.override","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36")
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument(f"--profile={directory}")
    options.set_preference('dom.webdriver.enabled', False)
    if headless:
        options.add_argument('--headless')
    driver = webdriver.Firefox(options=options)

    load_cookies()

    driver.get("https://freelikes.online/earn/youtube/ytlike")
    while True:
        try:
            main_window_handle = driver.current_window_handle
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[contains(concat( " ", @class, " " ), concat( " ", "insidebtn", " " ))]'))).click()

            window_handles = driver.window_handles
            if len(window_handles) > 1:
                new_window_handle = window_handles[-1]
                driver.switch_to.window(new_window_handle)
            try:
                like = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'YtLikeButtonViewModelHost')))
                if like.text == "Нравится" or like.text == "Подобається":
                    print("У канала скрыты лайки! Пропускаем!")
                    driver.get("https://freelikes.online/earn/youtube/ytlike")
                    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[contains(concat(" ", @class , " " ), concat( " ", "delete", " " ))]'))).click()
                else:
                    liked = like.get_attribute("aria-pressed")
                    if liked == True:
                        time.sleep(8)
                    else:
                        like.click()
                        time.sleep(8)
                    driver.close()
                    driver.switch_to.window(main_window_handle)
                    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '// *[contains(concat(" ", @class , " " ), concat( " ", "warning", " " ))]'))).click()
                    Error = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'alert'))).text
                    balance = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'points2'))).text
                    if '+' in Error:
                        print(f"Успешный лайк! За задание вы получили: {Error}. Баланс: {balance} ❤.")
                    else:
                        print("Не получилось поставить лайк заданию. Пробуем ещё раз!")
                        for i in range(2):
                            driver.get("https://freelikes.online/earn/youtube/ytlike")
                            main_window_handle = driver.current_window_handle
                            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH,'//*[contains(concat( " ", @class, " " ), concat( " ", "insidebtn", " " ))]'))).click()
                            window_handles = driver.window_handles
                            if len(window_handles) > 1:
                                new_window_handle = window_handles[-1]
                                driver.switch_to.window(new_window_handle)
                            like = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH,'//*[@id="segmented-like-button"]/ytd-toggle-button-renderer/yt-button-shape/button')))
                            liked = like.get_attribute("aria-pressed")
                            if liked == True:
                                time.sleep(4)
                            else:
                                like.click()
                                time.sleep(7)
                            driver.close()
                            driver.switch_to.window(main_window_handle)
                            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH,'// *[contains(concat(" ", @class , " " ), concat( " ", "warning", " " ))]'))).click()
                            Error = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'alert'))).text
                            balance = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'points2'))).text
                            if '+' in Error:
                                print(f"Успешный лайк! За задание вы получили: {Error}. Баланс: {balance} ❤.")
                        else:
                            print("Поставить лайк не получилось! Пропускаем задание!")
                            driver.get("https://freelikes.online/earn/youtube/ytlike")
                            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[contains(concat(" ", @class , " " ), concat( " ", "delete", " " ))]'))).click()
                    driver.refresh()
            except TimeoutException:
                print("Не удаёться найти кнопку лайка! Скорее всего видео заблокировано! Пропуск!")
                driver.get("https://freelikes.online/earn/youtube/ytlike")
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[contains(concat(" ", @class , " " ), concat( " ", "delete", " " ))]'))).click()
        except TimeoutException:
            print("Задания по лайкам закончились! Переходим к подпискам!")
            break
        driver.refresh()
    driver.quit()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="hahaha")

    # Добавляем аргументы
    parser.add_argument("subs", help="True/False", default=True)
    parser.add_argument("-s", "--headless_subs", help="True/False", default=False)
    parser.add_argument("likes", help="True/False", default=False)
    parser.add_argument("-l", "--headless_likes", help="True/False", default=False)
    args = parser.parse_args()
    while True:
        if args.subs == True:
            start_mining_subs(args.headless_subs)
        if args.likes == True:
            start_mining_likes(args.headless_likes)