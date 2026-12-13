---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Estaciones Meteorológicas"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las estaciones meteorológicas, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas_2/metadata.json"
    title: "Metadatos de geonode:estaciones_meteorologicas_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Estaciones Meteorológicas"
    alt_label:
      - "geonode:estaciones_meteorologicas_2"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3195
      sha256: "4f1c545bc0e1ed184508ceea24bc1315357aa78c8edecf64c9ebb6ccc5e95939"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3934
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21067
      sha256: "daf471cd9ff97fc94bc6007ed772a5207d87ab7709c4e0b3384f308d13553f81"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas_2/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.7925, -18.483333, -63.483333, -16.816667]
---

# Plan Director Cuenca Río Yapacaní – Estaciones Meteorológicas

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las estaciones meteorológicas, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:estaciones_meteorologicas_2`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-64.7925, -18.483333, -63.483333, -16.816667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas_2`).
[^metadata]: Metadatos de geonode:estaciones_meteorologicas_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas_2/datapackage.json`).
