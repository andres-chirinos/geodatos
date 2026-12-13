---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Geología Estructural"
description: "PDCRG (Plan Director de la Cuenca Río Grande). Muestra las estructuras geológicas en la Cuenca del Río Grande: Fallas, anticlinales y sinclinales"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estructura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estructura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructura/metadata.json"
    title: "Metadatos de geonode:estructura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Geología Estructural"
    alt_label:
      - "geonode:estructura"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estructura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estructura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 120757
      sha256: "d1332cd179d5413ae77795c7112b49c6838874315eb1ef8f13bff3b1fb5e9ed3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estructura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 360755
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estructura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110773
      sha256: "804247f82fa376dc32e0212c29ba6455d899fa0bc71a7ec5d71319dbcd93601f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructura/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.036517, -20.106326, -63.07112, -17.255764]
---

# Plan Director Cuenca Rio Grande - Geología Estructural

PDCRG (Plan Director de la Cuenca Río Grande). Muestra las estructuras geológicas en la Cuenca del Río Grande: Fallas, anticlinales y sinclinales

## Ficha técnica

- **Capa original:** `geonode:estructura`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estructura`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estructura)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1049
- **Extensión WGS84:** `[-67.036517, -20.106326, -63.07112, -17.255764]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estructura) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estructura`).
[^metadata]: Metadatos de geonode:estructura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructura/datapackage.json`).
