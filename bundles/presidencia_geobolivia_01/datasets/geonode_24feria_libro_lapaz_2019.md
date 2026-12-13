---
type: "Dataset"
title: "Localización de la XXIV Feria Internacional del Libro - Ciudad de La Paz_ Bolivia 2019"
description: "La 24a Feria Internacional del Libro (FIL) se desarrollará del 31 de julio al 11 de agosto en las instalaciones del Campo Ferial Chuquiago Marka en la zona de bajo seguencoma de la Ciudad de La Paz, en esta versión se contará al menos de 130 expositores, se tiene programado alrededor de 300 activid…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_24feria_libro_lapaz_2019/metadata.json"
    title: "Metadatos de geonode:24feria_libro_lapaz_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_24feria_libro_lapaz_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de la XXIV Feria Internacional del Libro - Ciudad de La Paz_ Bolivia 2019"
    alt_label:
      - "geonode:24feria_libro_lapaz_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5096
      sha256: "0b881c43ef6f4039a005aa69432333d172e1763d68e92203c783c324b1373aa2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1401
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16777
      sha256: "2d68b6e25c5dc17f69b1cfafed0dbae20833747dfb04df904a76ca8d373648eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_24feria_libro_lapaz_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_24feria_libro_lapaz_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_24feria_libro_lapaz_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.097278, -16.53834, -68.095734, -16.535039]
---

# Localización de la XXIV Feria Internacional del Libro - Ciudad de La Paz_ Bolivia 2019

La 24a Feria Internacional del Libro (FIL) se desarrollará del 31 de julio al 11 de agosto en las instalaciones del Campo Ferial Chuquiago Marka en la zona de bajo seguencoma de la Ciudad de La Paz, en esta versión se contará al menos de 130 expositores, se tiene programado alrededor de 300 actividades con 140 autores de los cuales 50 son extranjeros, habrá conversatorios, presentaciones de libros, seminarios y talleres entre otros. México esta como país invitado. Los horarios son lunes 5 y miércoles 7 agosto de 14:00 a 22:00, jueves y viernes de 10:00 a 22:00 y fines de semana de 10:00 a 23:00. La Fillp contará con cinco ejes temáticos denominados núcleos: “El último lector”, que abordará temas de literatura contemporánea hispanoamericana; “Preferiría no hacerlo”, enfocado en la crónica; “Ligeramente desenfocado”, que está dedicado la fotografía y el cine; “Estruendomudo”, dirigido hacia las lenguas indígenas; y “En línea” que contará con literatura e ilustración infanto juvenil, dato de la Cámara Departamental del Libro de La Paz y del Gobierno Autónomo Municipal de La Paz.

## Ficha técnica

- **Capa original:** `geonode:24feria_libro_lapaz_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.097278, -16.53834, -68.095734, -16.535039]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_24feria_libro_lapaz_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_24feria_libro_lapaz_2019`).
[^metadata]: Metadatos de geonode:24feria_libro_lapaz_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_24feria_libro_lapaz_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_24feria_libro_lapaz_2019/datapackage.json`).
