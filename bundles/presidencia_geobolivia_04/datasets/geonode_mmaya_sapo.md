---
type: "Dataset"
title: "Área Protegida \"Sapo\" D-2 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Sapo\" D-2, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. En la zona norte de la ciudad de Oruro, se encontraba ubicado una enorme piedra, que por la casualidad de las formas geológicas tenía la clara apariencia de un gigant…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_sapo/metadata.json"
    title: "Metadatos de geonode:mmaya_sapo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_sapo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Sapo\" D-2 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_sapo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2214
      sha256: "75ce80e331e30bbbdf1515a5eb5a3cd2d576d51500dae13f7c1f125f67067f61"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 605
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16709
      sha256: "b938091a78a7a59a247d8bc4655eef044086350b5b66e36bfbfc8cbc4a56015f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_sapo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_sapo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_sapo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.114081, -17.943245, -67.113881, -17.943033]
---

# Área Protegida "Sapo" D-2 - GAM Oruro

Información Geográfica del Área Protegida "Sapo" D-2, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. En la zona norte de la ciudad de Oruro, se encontraba ubicado una enorme piedra, que por la casualidad de las formas geológicas tenía la clara apariencia de un gigantesco sapo.

## Ficha técnica

- **Capa original:** `geonode:mmaya_sapo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.114081, -17.943245, -67.113881, -17.943033]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_sapo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_sapo`).
[^metadata]: Metadatos de geonode:mmaya_sapo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_sapo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_sapo/datapackage.json`).
