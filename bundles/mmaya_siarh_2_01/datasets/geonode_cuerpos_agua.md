---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Cuerpos de Agua"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de cuerpos de agua en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua/metadata.json"
    title: "Metadatos de geonode:cuerpos_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Cuerpos de Agua"
    alt_label:
      - "geonode:cuerpos_agua"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 125371
      sha256: "afdf6998007d5097127d817eaa16e7e62a1e8befe84281ecb350033065915af0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 320162
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58040
      sha256: "131d25d52effc71303313dce0574537a057f0a6c6f48fe2afee002ae4ce8bba1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.522348, -19.537251, -62.725746, -15.95035]
---

# Plan Director Cuenca Río Grande - Cuerpos de Agua

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de cuerpos de agua en la Cuenca  del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:cuerpos_agua`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-66.522348, -19.537251, -62.725746, -15.95035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpos_agua`).
[^metadata]: Metadatos de geonode:cuerpos_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpos_agua/datapackage.json`).
