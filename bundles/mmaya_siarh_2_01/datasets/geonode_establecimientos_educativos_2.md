---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní– Establecimientos Educativos"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de Establecimientos Educativos (Escuelas, Colegios y Centros Educativos) en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos_2/metadata.json"
    title: "Metadatos de geonode:establecimientos_educativos_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní– Establecimientos Educativos"
    alt_label:
      - "geonode:establecimientos_educativos_2"
      - "geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5556
      sha256: "a5c8dabc3801c6e4524129a9938c81adc8b82f26a427dafb4e49906320dd0ee6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14693
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22037
      sha256: "8b1aa1389c0a6ac417354fc2d25f1b6fe550876f5fe49ebf53744ecad3e0a840"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos_2/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.255778, -18.416243, -63.580719, -17.256075]
---

# Plan Director Cuenca Río Yapacaní– Establecimientos Educativos

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de Establecimientos Educativos (Escuelas, Colegios y Centros Educativos) en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:establecimientos_educativos_2`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-64.255778, -18.416243, -63.580719, -17.256075]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos_2`).
[^metadata]: Metadatos de geonode:establecimientos_educativos_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos_2/datapackage.json`).
