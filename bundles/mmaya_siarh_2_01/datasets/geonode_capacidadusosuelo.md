---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Capacidad Uso Suelo"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la capacidad de uso de suelo en la cuenca, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadusosuelo/metadata.json"
    title: "Metadatos de geonode:capacidadusosuelo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadusosuelo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Capacidad Uso Suelo"
    alt_label:
      - "geonode:capacidadusosuelo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3219035
      sha256: "8371377dfd50a790f2be675d4fd42e217a55dbcde924c81c1d1960b66e209546"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9522875
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1236738
      sha256: "b675ff8daa9a47f9451d48782ee39df45b8a84769c22e4d831a3650357e749a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadusosuelo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadusosuelo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadusosuelo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -17.059176, -68.063673, -15.954507]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Capacidad Uso Suelo

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la capacidad de uso de suelo en la cuenca,  en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:capacidadusosuelo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-69.231555, -17.059176, -68.063673, -15.954507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadusosuelo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capacidadusosuelo`).
[^metadata]: Metadatos de geonode:capacidadusosuelo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadusosuelo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadusosuelo/datapackage.json`).
