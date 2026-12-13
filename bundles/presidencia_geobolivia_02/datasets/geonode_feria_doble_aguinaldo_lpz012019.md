---
type: "Dataset"
title: "Feria Doble Aguinaldo Ciudades La Paz y El Alto, Bolivia 2019"
description: "El mapa muestra la localización de las ferias \"Doble Aguinaldo\" una es en el Campo Ferial Chuquiago Marka de la ciudad Nuestra Señora de La Paz y la otra en el Polideportivo Héroes de Octubre en la ciudad de El Alto, son 994 empresas que están inscritas, más de 600 empresas son micro y pequeñas emp…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_feria_doble_aguinaldo_lpz012019/metadata.json"
    title: "Metadatos de geonode:feria_doble_aguinaldo_lpz012019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_feria_doble_aguinaldo_lpz012019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Feria Doble Aguinaldo Ciudades La Paz y El Alto, Bolivia 2019"
    alt_label:
      - "geonode:feria_doble_aguinaldo_lpz012019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3921
      sha256: "78046253f6641624b357545d87613b0b999ff14c1fa75b9a1a97e86f0f237461"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1684
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18344
      sha256: "932143e8644ce814019e9366c666cf079368a5d6cb5261ccb7ef0ecb27a55c89"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_feria_doble_aguinaldo_lpz012019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_feria_doble_aguinaldo_lpz012019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_feria_doble_aguinaldo_lpz012019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.182478, -16.538343, -68.095719, -16.498369]
---

# Feria Doble Aguinaldo Ciudades La Paz y El Alto, Bolivia 2019

El mapa muestra la localización de las ferias "Doble Aguinaldo" una es en el Campo Ferial Chuquiago Marka de la ciudad Nuestra Señora de La Paz y la otra en el Polideportivo Héroes de Octubre en la ciudad de El Alto, son 994 empresas que están inscritas, más de 600 empresas son micro y pequeñas empresas, también medianas y grandes empresas, existen más de 11.500 productos que han ofertado entre micro, pequeña, mediana y grandes empresas en los rubros de alimentos, textiles, productos en cuero, metal mecánica, el tiempo de duración de las ferias comienza el 16 al 25 de enero del presente año. Estas empresas ofrecerán sus productos a servidores públicos y trabajadores que se favorecieron con el 15% del beneficio 'Esfuerzo por Bolivia'. El proceso técnico de digitalización y georeferenciación fue realizado por GeoBolivia con el dato obtenido del  Ministerio de Desarrollo Productivo y Economía Plural a fecha 18 de enero.

## Ficha técnica

- **Capa original:** `geonode:feria_doble_aguinaldo_lpz012019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.182478, -16.538343, -68.095719, -16.498369]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_feria_doble_aguinaldo_lpz012019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_feria_doble_aguinaldo_lpz012019`).
[^metadata]: Metadatos de geonode:feria_doble_aguinaldo_lpz012019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_feria_doble_aguinaldo_lpz012019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_feria_doble_aguinaldo_lpz012019/datapackage.json`).
