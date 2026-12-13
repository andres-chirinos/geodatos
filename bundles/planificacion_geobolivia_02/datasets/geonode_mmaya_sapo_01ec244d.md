---
type: "Dataset"
title: "Área Protegida \"Sapo\" D-2 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Sapo\" D-2, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. En la zona norte de la ciudad de Oruro, se encontraba ubicado una enorme piedra, que por la casualidad de las formas geológicas tenía la clara apariencia de un gigant…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sapo_01ec244d/metadata.json"
    title: "Metadatos de geonode:mmaya_sapo_01ec244d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sapo_01ec244d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Sapo\" D-2 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_sapo_01ec244d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2322
      sha256: "b9948ee6ff33a2459702048229d5c9db7923988ae7fe1ee9d97e99b6633e359a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 618
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16709
      sha256: "b938091a78a7a59a247d8bc4655eef044086350b5b66e36bfbfc8cbc4a56015f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sapo_01ec244d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sapo_01ec244d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sapo_01ec244d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.114081, -17.943245, -67.113881, -17.943033]
---

# Área Protegida "Sapo" D-2 - GAM Oruro

Información Geográfica del Área Protegida "Sapo" D-2, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. En la zona norte de la ciudad de Oruro, se encontraba ubicado una enorme piedra, que por la casualidad de las formas geológicas tenía la clara apariencia de un gigantesco sapo.

## Ficha técnica

- **Capa original:** `geonode:mmaya_sapo_01ec244d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.114081, -17.943245, -67.113881, -17.943033]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sapo_01ec244d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sapo_01ec244d`).
[^metadata]: Metadatos de geonode:mmaya_sapo_01ec244d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sapo_01ec244d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sapo_01ec244d/datapackage.json`).
