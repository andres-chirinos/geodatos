---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Aptitud de la Tierra_ Bolivia"
description: "El mapa muestra las aptitudes de la tierra de la Cuenca del Río Pampa Huari, son las categorías: Área de protección y uso agroforestal limitado, uso ganadero extensivo, uso agrícola extensivo, uso forestal múltiple limitado, uso agropecuario extensivo limitado, otras tierras de uso restringido y ur…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_aptitud/metadata.json"
    title: "Metadatos de geonode:criopampahuari_aptitud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_aptitud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Aptitud de la Tierra_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_aptitud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21476352
      sha256: "8d60212335ce64f15e630af95bacff3bc2e20734e3f546e9afd4a345f992452b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43985349
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7583301
      sha256: "6426d725bd576a1815b499fb9940d00e3877413fd5b305a170ae089ca649bb7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_aptitud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_aptitud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_aptitud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari - Aptitud de la Tierra_ Bolivia

El mapa muestra las aptitudes de la tierra de la Cuenca del Río Pampa Huari, son las categorías: Área de protección y uso agroforestal limitado, uso ganadero extensivo, uso agrícola extensivo, uso forestal múltiple limitado, uso agropecuario extensivo limitado, otras tierras de uso restringido y urbano. Información obtenida del Viceministerio de Recursos Hídricos y Riego a junio del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_aptitud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_aptitud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_aptitud`).
[^metadata]: Metadatos de geonode:criopampahuari_aptitud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_aptitud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_aptitud/datapackage.json`).
