---
type: "Dataset"
title: "XVIII Feria de Atención Gratuita del Sistema Único de Salud en la ciudad de Santa Cruz, Bolivia 2019"
description: "El mapa muestra la localización de la Unidad Educativa \"Luis Espinal Camps\", en la zona Los Lotes (Distrito 12) barrio Fortaleza, avenida 16 de Julio, en la ciudad de Santa Cruz de la Sierra, donde se realizó la XVIII feria de atención gratuita del Sistema Único de Salud (SUS) que contó con el Hosp…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospital_movil_salud_santacruz2019/metadata.json"
    title: "Metadatos de geonode:hospital_movil_salud_santacruz2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospital_movil_salud_santacruz2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "XVIII Feria de Atención Gratuita del Sistema Único de Salud en la ciudad de Santa Cruz, Bolivia 2019"
    alt_label:
      - "geonode:hospital_movil_salud_santacruz2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4263
      sha256: "690b33961247c208783430e7e5d79cd59de77efa0e75b3d77de1b884717b34e1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 947
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16719
      sha256: "e1c069b17fdb13352ad5380576d7e4eaba3d96e96cd5910fd3ef827c861cdbcf"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospital_movil_salud_santacruz2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospital_movil_salud_santacruz2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospital_movil_salud_santacruz2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.16113, -17.867962, -63.159821, -17.866703]
---

# XVIII Feria de Atención Gratuita del Sistema Único de Salud en la ciudad de Santa Cruz, Bolivia 2019

El mapa muestra la localización de la Unidad Educativa "Luis Espinal Camps", en la zona Los Lotes (Distrito 12) barrio Fortaleza, avenida 16 de Julio, en la ciudad de Santa Cruz de la Sierra, donde se realizó la XVIII feria de atención gratuita del Sistema Único de Salud (SUS) que contó con el Hospital Móvil que brindó atención médica gratuita en 23 especialidades y 10 servicios en salud, los 3 días viernes 31 de mayo al domingo 2 junio del presente año, en horarios de 7:30 am a 20:00 pm. continuado, se contó con 104 especialistas, 121 médicos generales, 243 profesionales y técnicos a la cabeza. Se batió récord con 54.381 atenciones médicas especializadas y servicios de salud brindados a la población, con solo presentación de su cédula de identidad el paciente accedió a; dermatología, cardiología, pediatría, medicina interna, gastroenterología, nefrología, neurología, neuro-pediatria, otorrinolaringología, oftalmología, endocrinología, traumatología, gineco-obstetricia, cirugía, psiquiatría, imagenología, reumatología, angiología, urología, emergenciología, alergología, fisiatría y psicología, además de odontología, nutrición, laboratorio, ecografía, farmacia, electrocardiograma, enfermería, colposcopia y optometría. El proceso técnico de digitalización y georeferenciación fue realizado por GeoBolivia con el dato obtenido del Ministerio de Salud a junio 2019.

## Ficha técnica

- **Capa original:** `geonode:hospital_movil_salud_santacruz2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.16113, -17.867962, -63.159821, -17.866703]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospital_movil_salud_santacruz2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospital_movil_salud_santacruz2019`).
[^metadata]: Metadatos de geonode:hospital_movil_salud_santacruz2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospital_movil_salud_santacruz2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospital_movil_salud_santacruz2019/datapackage.json`).
