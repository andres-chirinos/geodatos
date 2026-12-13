---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Mancomunidad Chq. Norte"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad de Chq. Norte. Información provista en el marco del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_norte/metadata.json"
    title: "Metadatos de geonode:mancomunidad_chuquisaca_norte en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_norte/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Mancomunidad Chq. Norte"
    alt_label:
      - "geonode:mancomunidad_chuquisaca_norte"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 129722
      sha256: "b83e054787ee2d87e6d94ffa34976af3f20ff1cd243f24753f382c16463232c1"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 363422
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68596
      sha256: "84e3e454177c4182e120af5523e18cbe00d4e7216da9f02d012cd9426db29269"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_norte/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_norte/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_norte/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.694703, -19.669595, -64.478396, -18.346145]
---

# Plan Director Cuenca Rio Grande - Mancomunidad Chq. Norte

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad de Chq. Norte. Información provista en el marco del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:mancomunidad_chuquisaca_norte`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-65.694703, -19.669595, -64.478396, -18.346145]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_norte/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_chuquisaca_norte`).
[^metadata]: Metadatos de geonode:mancomunidad_chuquisaca_norte en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_norte/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_chuquisaca_norte/datapackage.json`).
