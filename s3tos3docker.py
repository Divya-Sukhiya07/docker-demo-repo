import boto3

client = boto3.client('s3',region_name='ap-south-1',
                      aws_access_key_id='',
                      aws_secret_access_key='')
source = 's3-docker-demo'
destination = 's3-docker-destination'
files = []


def s3_list_files():
    response = client.list_objects(
        Bucket=source)
    for content in response['Contents']:
        files.append(content['Key'])
    return files


def s3_copy_to_dest(files):
    for file in files:
        response = client.copy_object(Bucket=destination, CopySource={'Bucket': source, 'Key': file}, Key=file)
        s3_source_delete(file)
    return True


def s3_source_delete(file):
    client.delete_object(
        Bucket=source,
        Key=file)


def main():
    files = s3_list_files()
    s3_copy_to_dest(files)

if __name__ == '__main__':
    main()