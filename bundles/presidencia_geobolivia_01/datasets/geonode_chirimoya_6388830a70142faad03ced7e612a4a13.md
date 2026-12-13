---
type: "Dataset"
title: "Producción de Chirimoya en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, Yungas del Norte y los Valles Cerrados. Se identifican dos zonas de mayor producción de esta fruta, por un lado, se ubica al sur-este de la zona de los Yungas del Norte y nor-este de la zona de los Valles Cerrados. Por…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13/metadata.json"
    title: "Metadatos de geonode:chirimoya_6388830a70142faad03ced7e612a4a13 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Chirimoya en el Departamento de La Paz"
    alt_label:
      - "geonode:chirimoya_6388830a70142faad03ced7e612a4a13"
      - "geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 769272
      sha256: "f6d961212339f915665b3582006a9c89bae99d97a6aec167659006b5f173ba15"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1728711
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114400
      sha256: "acd36de8ba62b27b5c1918a6758ceb6f7fcc5c23ed11b8e2c8ceab269d2b8faf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Chirimoya en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, Yungas del Norte y los Valles Cerrados. Se identifican dos zonas de mayor producción de esta fruta, por un lado, se ubica al sur-este de la zona de los Yungas del Norte y nor-este de la zona de los Valles Cerrados. Por otro lado, zonas potenciales de producción se ubican al oeste de la zona de los Yungas del Norte y nor-oeste de la zona de los Valles Cerrados. La producción de los municipios de Cairoma, Sorata, Cajuata, Tacacoma y Ayata representan el 85% a nivel departamental. Los principales municipios productores de Chirimoya en el departamento son Cairoma y Sorata, alcanzando el 69% de la producción.

## Ficha técnica

- **Capa original:** `geonode:chirimoya_6388830a70142faad03ced7e612a4a13`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13`).
[^metadata]: Metadatos de geonode:chirimoya_6388830a70142faad03ced7e612a4a13 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13/datapackage.json`).
