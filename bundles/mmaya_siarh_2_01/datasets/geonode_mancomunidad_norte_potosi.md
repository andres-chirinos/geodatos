---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Mancomunidad Norte Potosí"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad del Norte de Potosí. Información provista en el marco del Plan Director de la Cuenca del Río Grande."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_norte_potosi/metadata.json"
    title: "Metadatos de geonode:mancomunidad_norte_potosi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_norte_potosi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Mancomunidad Norte Potosí"
    alt_label:
      - "geonode:mancomunidad_norte_potosi"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 360818
      sha256: "d4ac42e40572347984799084fa55df59738c0ba6646d22aba195cbc0fb9f41b2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 970372
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101282
      sha256: "a8c15a55ce14148e010d492169118f8de238fc94993379dcb633d40c73760587"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_norte_potosi/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_norte_potosi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_norte_potosi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.772998, -19.07476, -65.345041, -17.801214]
---

# Plan Director Cuenca Rio Grande - Mancomunidad Norte Potosí

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad del Norte de Potosí. Información provista en el marco del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:mancomunidad_norte_potosi`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-66.772998, -19.07476, -65.345041, -17.801214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_norte_potosi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_norte_potosi`).
[^metadata]: Metadatos de geonode:mancomunidad_norte_potosi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_norte_potosi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_norte_potosi/datapackage.json`).
