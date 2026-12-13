---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Centros Educativos"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de los centro educativos, en el marco del Plan Director de la Cuenca Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos/metadata.json"
    title: "Metadatos de geonode:centros_educativos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Centros Educativos"
    alt_label:
      - "geonode:centros_educativos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4160
      sha256: "a8234f9714cd2f96f42ea761cabf2acde3df0d06d895e473ec52170012a0b9b3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5621
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20943
      sha256: "965cd4b107cedf44f8ef5c5fd102dca1cf19a5288c7b44faf4ae55e9c4f9b9ad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.377173, -17.814324, -65.741388, -17.326896]
---

# Plan Director Cuenca Río Rocha – Centros Educativos

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de los centro educativos, en el marco del Plan Director de la Cuenca Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:centros_educativos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-66.377173, -17.814324, -65.741388, -17.326896]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos`).
[^metadata]: Metadatos de geonode:centros_educativos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos/datapackage.json`).
