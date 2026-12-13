---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Riesgos de Inundación"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de zonas con riesgos de inundación categorizados en alto, medio y bajo, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgo_inundacion/metadata.json"
    title: "Metadatos de geonode:riesgo_inundacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgo_inundacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Riesgos de Inundación"
    alt_label:
      - "geonode:riesgo_inundacion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 905316
      sha256: "9c44c3afbc14a1133e3644c4090fc68f5d205c4ea6de5ea231e5ec86ef4df28c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2385409
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 284417
      sha256: "8e9d2971db252bffac939ab47f75a652e9870e7b179ef653cbd50a4c358a19a6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgo_inundacion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgo_inundacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgo_inundacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.488274, -18.554223, -63.466015, -15.97016]
---

# Plan Director Cuenca Río Yapacaní – Riesgos de Inundación

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de zonas con riesgos de inundación categorizados en alto, medio y bajo, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:riesgo_inundacion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.488274, -18.554223, -63.466015, -15.97016]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgo_inundacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riesgo_inundacion`).
[^metadata]: Metadatos de geonode:riesgo_inundacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgo_inundacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgo_inundacion/datapackage.json`).
