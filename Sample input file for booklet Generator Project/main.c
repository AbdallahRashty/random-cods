//Abdallah Rashty 200201125
# include <stdio.h>
# include <string.h>
# include <ctype.h>
# include <stdlib.h>
# include <time.h>

typedef struct{
    int Question_number;
    char Question_body[500];
    char option_A[100];
    char option_B[100];
    char option_C[100];
    char option_D[100];
    char Answer[100];
} Question;

typedef struct{
    Question Questions;
} Qestion_Bank;

void Shuffle_array(Qestion_Bank QestionsArray[]){
    int size = 32;
    Qestion_Bank temp;
    srand(time(NULL));

    for(int i = 0; i < size; i++){  
        int rand_index = rand() % size;
        temp = QestionsArray[i];
        QestionsArray[i] = QestionsArray[rand_index];
        QestionsArray[rand_index] = temp;
    }
}

void Shuffle_A(Qestion_Bank QestionsArray[]){
    int size = 32;
    char temp[255];
    srand(time(NULL));
    char temp_A[4][255];
    for(int i = 0; i < size; i++){  
        // Copy the options to temp_A
        strcpy(temp_A[0], QestionsArray[i].Questions.option_A);
        strcpy(temp_A[1], QestionsArray[i].Questions.option_B);
        strcpy(temp_A[2], QestionsArray[i].Questions.option_C);
        strcpy(temp_A[3], QestionsArray[i].Questions.option_D);
        // Shuffle temp_A
        for(int j = 0; j < sizeof(temp_A)/sizeof(temp_A[0]); j++){
            int rand_index = rand() % 4;
            strcpy(temp, temp_A[j]);
            strcpy(temp_A[j],temp_A[rand_index]);
            strcpy(temp_A[rand_index],temp);
        }
        // Adjust the shuffled options
        strcpy(temp_A[0], strcat("A.", temp_A[0]+2));
        strcpy(temp_A[1], strcat("B.", temp_A[1]+2));
        strcpy(temp_A[2], strcat("C.", temp_A[2]+2));
        strcpy(temp_A[3], strcat("D.", temp_A[3]+2));
        // Putting everything back
        strcpy(QestionsArray[i].Questions.option_A, temp_A[0]);
        strcpy(QestionsArray[i].Questions.option_B, temp_A[1]);
        strcpy(QestionsArray[i].Questions.option_C, temp_A[2]);
        strcpy(QestionsArray[i].Questions.option_D, temp_A[3]);
        // printf("%s\n",QestionsArray[i].Questions.option_A);
        // printf("%s\n",QestionsArray[i].Questions.option_B);
        // printf("%s\n",QestionsArray[i].Questions.option_C);
        // printf("%s\n",QestionsArray[i].Questions.option_D);
    }
}

int main(){
    int NumberOfBooklets;
    int NumberOfQuestion;
    printf("\nEnter the number of booklets you want to make: ");
    scanf("%d",&NumberOfBooklets);
    do{
        printf("\nEnter the number of question you want to make in every booklets Note there are 32 question: ");
        scanf("%d",&NumberOfQuestion);
        if(NumberOfQuestion > 32){
            printf("\nyou can not make number of question more than 32!!!\n");
        }
        else{
            break;
        }
    }while(1<2);
    
    int Question_number_holder = 1;
    char Question_holder[500];
    const char option_A_holder[] = "a.";
    const char option_B_holder[] = "b.";
    const char option_C_holder[] = "c.";
    const char option_D_holder[] = "d.";
    const char Answer_holder[] = "ANS:";
    FILE *pF = fopen("sample.txt", "r");
    Qestion_Bank Qestion_array[32];

    if (pF == NULL) {
        printf("Unable to open file!\n"); // print this error message if flie not found
    } 
    else{
        while (fgets(Question_holder, sizeof(Question_holder), pF) != NULL){
            
            if(isspace((unsigned char)*Question_holder)){ // this part ignores spaces
                continue;
            }
            if(strncmp(Answer_holder, Question_holder, 4) == 0){
                
                strcpy(Qestion_array[Question_number_holder-1].Questions.Answer, Question_holder);
                //printf("%s\n",Qestion_array[Question_number_holder-1].Questions.Answer);
                Question_number_holder++;
            }
            else if(strncmp(option_A_holder, Question_holder, 2) == 0){
                
                strcpy(Qestion_array[Question_number_holder-1].Questions.option_A, Question_holder);
                //printf("%s\n",Qestion_array[Question_number_holder-1].Questions.option_A);
            }
            else if(strncmp(option_B_holder, Question_holder, 2) == 0){
                
                strcpy(Qestion_array[Question_number_holder-1].Questions.option_B, Question_holder);
                //printf("%s\n",Qestion_array[Question_number_holder-1].Questions.option_B);
            }
            else if(strncmp(option_C_holder, Question_holder, 2) == 0){
                
                strcpy(Qestion_array[Question_number_holder-1].Questions.option_C, Question_holder);
                //printf("%s\n",Qestion_array[Question_number_holder-1].Questions.option_C);
            }
            else if(strncmp(option_D_holder, Question_holder, 2) == 0){
                strcpy(Qestion_array[Question_number_holder-1].Questions.option_D, Question_holder);
                //printf("%s\n",Qestion_array[Question_number_holder-1].Questions.option_D);
            }
            else{
                Qestion_array[Question_number_holder-1].Questions.Question_number = Question_number_holder;
                //printf("%d\n", Question_number_holder);
                strcpy(Qestion_array[Question_number_holder-1].Questions.Question_body, Question_holder + 4);
                //printf("%s\n",Qestion_array[Question_number_holder-1].Questions.Question_body);
            }
        }
        fclose(pF);
    }
    char Qholder[255];
    char Aholder[255];
    FILE *pFQ; 
    FILE *pFA;
    for(int i = 1; i <= NumberOfBooklets; i++){
        sprintf(Qholder, "./questions booklet/exam_%d.txt", i);
        sprintf(Aholder, "./anwsers booklet/anwsers_%d.txt", i);
        pFQ = fopen(Qholder, "w");
        pFA = fopen(Aholder, "w");
        Shuffle_array(Qestion_array); //Shuffle all Question
        Shuffle_A(Qestion_array);//Shuffle Answer

        for(int j = 0; j < NumberOfQuestion; j++){
            // print everything in the files
            fprintf(pFQ, "%d. ", Qestion_array[j].Questions.Question_number); //
            fprintf(pFQ, "%s", Qestion_array[j].Questions.Question_body);   
            fprintf(pFQ, "%s", Qestion_array[j].Questions.option_A);        
            fprintf(pFQ, "%s", Qestion_array[j].Questions.option_B);        
            fprintf(pFQ, "%s", Qestion_array[j].Questions.option_C);        
            fprintf(pFQ, "%s", Qestion_array[j].Questions.option_D);
            fprintf(pFQ,"\n");        
            fprintf(pFA, "%d. ", Qestion_array[j].Questions.Question_number); 
            fprintf(pFA, "%s", Qestion_array[j].Questions.Answer);
            fprintf(pFA,"\n");     
        }  
        fclose(pFQ);
        fclose(pFA);
    }
    return 0;
}

