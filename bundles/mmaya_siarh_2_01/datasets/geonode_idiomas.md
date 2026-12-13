---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Idiomas"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra información de idiomas que hablan en la región de la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_idiomas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_idiomas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_idiomas/metadata.json"
    title: "Metadatos de geonode:idiomas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_idiomas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Idiomas"
    alt_label:
      - "geonode:idiomas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_idiomas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_idiomas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1268739
      sha256: "eb2247c080fdf3e12b6ea985b5f0a4db9af703fc232735291e51cd8d8dc457f9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_idiomas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2611514
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_idiomas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102683
      sha256: "41ce0b9d219948f995ffa1550fa2c9cf45e3de45b97f51981f970856f0a0bb75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_idiomas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_idiomas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_idiomas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director Cuenca Río Grande - Idiomas

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra información de idiomas que hablan en la región de la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:idiomas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_idiomas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_idiomas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_idiomas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_idiomas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_idiomas`).
[^metadata]: Metadatos de geonode:idiomas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_idiomas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_idiomas/datapackage.json`).
