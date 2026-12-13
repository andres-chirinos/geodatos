---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Fuetes de Agua EPSAS"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la ubicación de las fuentes de agua de las Empresas Prestadoras de Servicio de Agua dentro de la Cuenca del Rio Guadalquivir, compilada en base de datos proporcionados por la Autoridad de Fiscalización y Control Social de Agua Potable y…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fuentes_espsas/metadata.json"
    title: "Metadatos de geonode:fuentes_espsas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fuentes_espsas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Fuetes de Agua EPSAS"
    alt_label:
      - "geonode:fuentes_espsas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9091
      sha256: "9c6bb878e70cb940301241445aee995af4ee47bedfad459f65ce61efd3d5a5cc"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31807
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30668
      sha256: "7d9241e9267f4058f6d6ab5e040c59f9ed50584eced0ea52d3b5ec72766f6865"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fuentes_espsas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fuentes_espsas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fuentes_espsas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.993533, -22.03419, -64.508964, -21.281755]
---

# Plan Director Cuenca Río Guadalquivir - Fuetes de Agua EPSAS

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la ubicación de las fuentes  de agua  de las Empresas Prestadoras de Servicio de Agua dentro de la Cuenca del Rio Guadalquivir, compilada en base de datos proporcionados por la Autoridad de Fiscalización y Control Social de Agua Potable y Saneamiento Básico.

## Ficha técnica

- **Capa original:** `geonode:fuentes_espsas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 117
- **Extensión WGS84:** `[-64.993533, -22.03419, -64.508964, -21.281755]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fuentes_espsas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fuentes_espsas`).
[^metadata]: Metadatos de geonode:fuentes_espsas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fuentes_espsas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fuentes_espsas/datapackage.json`).
