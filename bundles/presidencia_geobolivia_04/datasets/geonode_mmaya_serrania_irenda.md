---
type: "Dataset"
title: "Área Guaraní de Manejo del Agua \"I Renda\" (AGMA I) - GAIOC Charagua Iyambae"
description: "Información geográfica del Área Guaraní de Manejo del Agua \"I Renda\" (AGMA I), creada mediante Ley Autonómica No 041/2019 del 04 de diciembre de 2019. Tiene como objetivo preservar y conservar las fuentes de agua superficiales y subterráneas que garanticen el desarrollo sostenible de la población d…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serrania_irenda/metadata.json"
    title: "Metadatos de geonode:mmaya_serrania_irenda en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serrania_irenda/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Guaraní de Manejo del Agua \"I Renda\" (AGMA I) - GAIOC Charagua Iyambae"
    alt_label:
      - "geonode:mmaya_serrania_irenda"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24553
      sha256: "118ce9b68f1272efc553a7a4ab39f34152d6bdcc8720bcf0bdfcf76de11b5fec"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58474
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26072
      sha256: "2fad08483ef456049019c6beed1138b71a495d6378fab251c5ce5981d7f4d39e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serrania_irenda/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serrania_irenda/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serrania_irenda/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.481871, -20.279682, -63.154088, -18.948636]
---

# Área Guaraní de Manejo del Agua "I Renda" (AGMA I) - GAIOC Charagua Iyambae

Información geográfica del Área Guaraní de Manejo del Agua "I Renda" (AGMA I), creada mediante Ley Autonómica No 041/2019 del 04 de diciembre de 2019. Tiene como objetivo preservar y conservar las fuentes de agua superficiales y subterráneas que garanticen el desarrollo sostenible de la población de la AIOC Charagua Iyambae.

## Ficha técnica

- **Capa original:** `geonode:mmaya_serrania_irenda`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.481871, -20.279682, -63.154088, -18.948636]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serrania_irenda/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serrania_irenda`).
[^metadata]: Metadatos de geonode:mmaya_serrania_irenda en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serrania_irenda/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serrania_irenda/datapackage.json`).
