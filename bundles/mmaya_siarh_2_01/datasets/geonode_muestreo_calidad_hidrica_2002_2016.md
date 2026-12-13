---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Calidad Hídrica"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación del punto de muestreo y la información relevante del estudio de la calidad hídrica , en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_muestreo_calidad_hidrica_2002_2016/metadata.json"
    title: "Metadatos de geonode:muestreo_calidad_hidrica_2002_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_muestreo_calidad_hidrica_2002_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Calidad Hídrica"
    alt_label:
      - "geonode:muestreo_calidad_hidrica_2002_2016"
      - "geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33811
      sha256: "78b86feda3afaa39d5949a05eb5683efe9bd9329c0fc270be1633b459f716508"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 215138
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26183
      sha256: "affd718000ad0d7d6fc23ca5b6387c4c18e021a5ce766caa606098273dd626c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_muestreo_calidad_hidrica_2002_2016/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_muestreo_calidad_hidrica_2002_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_muestreo_calidad_hidrica_2002_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.270776, -21.512637, -65.696953, -21.132498]
---

# Plan Director Cuenca Río Tupiza – Calidad Hídrica

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación del punto de  muestreo y la información relevante  del estudio de la calidad hídrica ,  en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:muestreo_calidad_hidrica_2002_2016`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 135
- **Extensión WGS84:** `[-66.270776, -21.512637, -65.696953, -21.132498]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_muestreo_calidad_hidrica_2002_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_muestreo_calidad_hidrica_2002_2016`).
[^metadata]: Metadatos de geonode:muestreo_calidad_hidrica_2002_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_muestreo_calidad_hidrica_2002_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_muestreo_calidad_hidrica_2002_2016/datapackage.json`).
