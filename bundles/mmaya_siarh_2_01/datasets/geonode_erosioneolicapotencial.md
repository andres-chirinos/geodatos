---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Erosion Eolica Potencial"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la erosion eolico potencial, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosioneolicapotencial/metadata.json"
    title: "Metadatos de geonode:erosioneolicapotencial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosioneolicapotencial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Erosion Eolica Potencial"
    alt_label:
      - "geonode:erosioneolicapotencial"
      - "geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60862
      sha256: "c9e1671b64be053ef3992d8b6f9bae13060e73eb01dbe18859bb26e6e95db9ca"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 145205
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48330
      sha256: "8c75efc3d5ca932837a3450f69d75ab1631877dfbe61939eb7253490f0d48f60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosioneolicapotencial/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosioneolicapotencial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosioneolicapotencial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231505, -17.059355, -68.063712, -15.954252]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Erosion Eolica Potencial

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la erosion eolico potencial, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:erosioneolicapotencial`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.231505, -17.059355, -68.063712, -15.954252]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosioneolicapotencial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_erosioneolicapotencial`).
[^metadata]: Metadatos de geonode:erosioneolicapotencial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosioneolicapotencial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosioneolicapotencial/datapackage.json`).
