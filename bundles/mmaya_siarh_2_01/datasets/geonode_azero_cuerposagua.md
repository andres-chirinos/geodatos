---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Cuerpos de Agua"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra los cuerpos de agua a partir del análisis de imágenes del satélite Sentinel-2 de Julio de 2017, en el marco del estudio: Diagnóstico Integral y formulación de la propuesta de lineamientos estratégicos e institucionales para el PDCRA(2018), a una…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cuerposagua/metadata.json"
    title: "Metadatos de geonode:azero_cuerposagua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cuerposagua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Cuerpos de Agua"
    alt_label:
      - "geonode:azero_cuerposagua"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57507
      sha256: "9a8f9cbf4f318e8d330650768451897ab07c5846968dd1147cd934f799f3f627"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 169467
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25247
      sha256: "b6de8ec6dd9a1ae81101d50ba4d6ff9e30ef8c754632e6a5ebe0dbfd1ae348a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cuerposagua/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cuerposagua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cuerposagua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.442769, -19.632462, -64.115983, -19.114605]
---

# Plan Director Cuenca Río Azero - Cuerpos de Agua

PDCRA (Plan Director de la Cuenca Río Azero). Muestra los cuerpos de agua a partir del análisis de imágenes del satélite Sentinel-2 de Julio de 2017, en el marco del estudio: Diagnóstico Integral y formulación de la propuesta de lineamientos estratégicos e institucionales para el PDCRA(2018), a una escala de 1:50.000.

## Ficha técnica

- **Capa original:** `geonode:azero_cuerposagua`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-64.442769, -19.632462, -64.115983, -19.114605]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cuerposagua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_cuerposagua`).
[^metadata]: Metadatos de geonode:azero_cuerposagua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cuerposagua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cuerposagua/datapackage.json`).
