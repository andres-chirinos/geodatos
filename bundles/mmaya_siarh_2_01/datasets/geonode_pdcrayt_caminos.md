---
type: "Dataset"
title: "Plan Director Cuenca Rio Arque y Tapacarí - Caminos"
description: "PDCRAyT (Plan Director de la Cuenca Rio Arque y Tapacari). Muestra la georreferenciación y la información relevante de Caminos en la cuenca del Plan Director de la Cuenca del Rio Arque y Tapacari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrayt_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Arque y Tapacarí - Caminos"
    alt_label:
      - "geonode:pdcrayt_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1549338
      sha256: "73b3d3639e5605074e9034c174dd6f48dd176cf485795c72a683107d509ae547"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4438685
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 404267
      sha256: "2293a4c40941a469d7d96883f974e6485d61908055c6890f5a8ddcf87b0390ad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.902965, -18.303756, -66.1669, -17.355159]
---

# Plan Director Cuenca Rio Arque y Tapacarí - Caminos

PDCRAyT (Plan Director de la Cuenca Rio Arque y Tapacari). Muestra la georreferenciación y la información relevante  de Caminos en la cuenca del Plan Director de la Cuenca del Rio Arque y Tapacari.

## Ficha técnica

- **Capa original:** `geonode:pdcrayt_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2564
- **Extensión WGS84:** `[-66.902965, -18.303756, -66.1669, -17.355159]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_caminos`).
[^metadata]: Metadatos de geonode:pdcrayt_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_caminos/datapackage.json`).
