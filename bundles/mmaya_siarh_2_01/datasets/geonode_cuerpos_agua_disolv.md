---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Cuerpos de Agua"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra la cobertura de los cuerpos de agua de la cuenca del rio Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua_disolv/metadata.json"
    title: "Metadatos de geonode:cuerpos_agua_disolv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua_disolv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Cuerpos de Agua"
    alt_label:
      - "geonode:cuerpos_agua_disolv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18311
      sha256: "54c8f09b2734ef5952600f4623bde09193417f4b177dc5c26c9fba041b9bf657"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54165
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26877
      sha256: "2bea1407496336dce55daa527dd0afb1ac33d4ed25de3ca0018a2d05124ac8c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua_disolv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua_disolv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua_disolv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.032512, -19.753349, -65.556303, -19.331185]
---

# Plan Director Cuenca Río Pampa Huari – Cuerpos de Agua

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra la cobertura de los cuerpos de agua de la  cuenca del rio Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:cuerpos_agua_disolv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-66.032512, -19.753349, -65.556303, -19.331185]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua_disolv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua_disolv`).
[^metadata]: Metadatos de geonode:cuerpos_agua_disolv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua_disolv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua_disolv/datapackage.json`).
