---
type: "Dataset"
title: "Área de Vida del Guajukaka (Guanaco) Zona Alto Isoso\" - GAIOC de Charagua Iyambae"
description: "Información geográfica del Área de Vida del Guajukaka (Guanaco) Zona Alto Isoso, creado a través de la Ley Autonómica No 034/2019 de fecha 27 de junio de 2019, ubicado en la Zona Alto Isoso, en el Gobierno Autónomo Indígena Originario Campesino de Charagua Iyambe."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_guanaco/metadata.json"
    title: "Metadatos de geonode:mmaya_guanaco en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_guanaco/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área de Vida del Guajukaka (Guanaco) Zona Alto Isoso\" - GAIOC de Charagua Iyambae"
    alt_label:
      - "geonode:mmaya_guanaco"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6804
      sha256: "c40fef695120ec6fd6b3ce77ec02810a4e546869c9519a24fbee4850746317f5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5168
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21030
      sha256: "6a7cb99923a6d2b87ea191c90d2966a629901f0c850b9e1a6a78e346089f758a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_guanaco/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_guanaco/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_guanaco/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.849941, -20.464292, -62.037827, -19.902616]
---

# Área de Vida del Guajukaka (Guanaco) Zona Alto Isoso" - GAIOC de Charagua Iyambae

Información geográfica del Área de Vida del Guajukaka (Guanaco) Zona Alto Isoso, creado a través de la Ley Autonómica No 034/2019 de fecha 27 de junio de 2019, ubicado en la Zona Alto Isoso, en el Gobierno Autónomo Indígena Originario Campesino de Charagua Iyambe.

## Ficha técnica

- **Capa original:** `geonode:mmaya_guanaco`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.849941, -20.464292, -62.037827, -19.902616]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_guanaco/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_guanaco`).
[^metadata]: Metadatos de geonode:mmaya_guanaco en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_guanaco/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_guanaco/datapackage.json`).
