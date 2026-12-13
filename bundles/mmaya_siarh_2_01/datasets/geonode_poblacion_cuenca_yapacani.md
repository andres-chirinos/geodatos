---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Poblaciones"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de los centros poblados, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_cuenca_yapacani/metadata.json"
    title: "Metadatos de geonode:poblacion_cuenca_yapacani en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_cuenca_yapacani/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Poblaciones"
    alt_label:
      - "geonode:poblacion_cuenca_yapacani"
      - "geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14488
      sha256: "7e7f130f2ebce7741afd9f0dde7e751ab4c28cda2bcfab8bc8b37c13d80e50fa"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60745
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26847
      sha256: "9e5edb7b6374b57a4ce3dbb94389929ae1f68d325cfe22e54692d2b7b6d3cd0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_cuenca_yapacani/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_cuenca_yapacani/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_cuenca_yapacani/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.313076, -18.527794, -63.482433, -16.380975]
---

# Plan Director Cuenca Río Yapacaní – Poblaciones

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de los  centros poblados, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:poblacion_cuenca_yapacani`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 205
- **Extensión WGS84:** `[-64.313076, -18.527794, -63.482433, -16.380975]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_cuenca_yapacani/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_cuenca_yapacani`).
[^metadata]: Metadatos de geonode:poblacion_cuenca_yapacani en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_cuenca_yapacani/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_cuenca_yapacani/datapackage.json`).
