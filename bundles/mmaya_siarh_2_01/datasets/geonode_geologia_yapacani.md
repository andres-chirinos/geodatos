---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Geologia"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante de las unidades geológicas, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_yapacani/metadata.json"
    title: "Metadatos de geonode:geologia_yapacani en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_yapacani/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Geologia"
    alt_label:
      - "geonode:geologia_yapacani"
      - "geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 640843
      sha256: "1ed08bc2cacbc92189ec18b10012945117a494fbc457735688bbbda77af6e9dd"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1391094
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108462
      sha256: "4cc24e6eacde3174e4dc459d8d7ae4f7323e7e7503c36e6228e4c47d872d2d0e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_yapacani/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_yapacani/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_yapacani/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.488274, -18.554223, -63.466015, -15.969997]
---

# Plan Director Cuenca Río Yapacaní - Geologia

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante de las unidades geológicas, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:geologia_yapacani`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-64.488274, -18.554223, -63.466015, -15.969997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_yapacani/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_yapacani`).
[^metadata]: Metadatos de geonode:geologia_yapacani en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_yapacani/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_yapacani/datapackage.json`).
