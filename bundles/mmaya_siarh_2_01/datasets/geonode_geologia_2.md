---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Geología"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la geologia y la informacion relevante, en el marco del Plan Director Cuenca Rio Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geologia_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_2/metadata.json"
    title: "Metadatos de geonode:geologia_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Geología"
    alt_label:
      - "geonode:geologia_2"
      - "geodatosbolivia_mmaya_siarh_2_geonode_geologia_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1418650
      sha256: "b84c03c3f4bcd6942170c8629cba6b55fa8bbfce095282ce3b0074aaaf76ddab"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4637867
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 442709
      sha256: "76cb5832323dc6bc9464c67a07f29daeb75ec271b4ca1ef1a971859b4c80ec61"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_2/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.535995, -17.870166, -65.581244, -17.231791]
---

# Plan Director Cuenca Río Rocha - Geología

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la geologia y la informacion relevante, en el marco del Plan Director Cuenca Rio Rocha.

## Ficha técnica

- **Capa original:** `geonode:geologia_2`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_geologia_2`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_2)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 517
- **Extensión WGS84:** `[-66.535995, -17.870166, -65.581244, -17.231791]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geologia_2) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_2`).
[^metadata]: Metadatos de geonode:geologia_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_2/datapackage.json`).
