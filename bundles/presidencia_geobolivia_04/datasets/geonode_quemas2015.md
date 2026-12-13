---
type: "Dataset"
title: "Quemas del 2013 al 2015 Bolivia - ABT_ 2016"
description: "Esta plantilla presenta los descriptores para la catalogación de datos vectoriales en GeoBolivia, elaborada en base al Perfil Nacional de Metadatos Geográficos de la IDE-EPB v1.2 de junio de 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quemas2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_quemas2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quemas2015/metadata.json"
    title: "Metadatos de geonode:quemas2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quemas2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Quemas del 2013 al 2015 Bolivia - ABT_ 2016"
    alt_label:
      - "geonode:quemas2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_quemas2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quemas2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 205488936
      sha256: "7f1dfa28724828ac030fd625b92ac3d3141c94c511fd2e065cc357098361f75c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quemas2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 611806543
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quemas2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49613003
      sha256: "703267a5c094de16f1e192bb7ceb913c84147f59d860cd21133fc03f3bfdfa25"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quemas2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quemas2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quemas2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572759, -22.873405, -57.559788, -9.666678]
---

# Quemas del 2013 al 2015 Bolivia - ABT_ 2016

Esta plantilla presenta los descriptores para la catalogación de datos vectoriales en GeoBolivia, elaborada en base al Perfil Nacional de Metadatos Geográficos de la IDE-EPB v1.2 de junio de 2015.

## Ficha técnica

- **Capa original:** `geonode:quemas2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_quemas2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quemas2015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 397019
- **Extensión WGS84:** `[-69.572759, -22.873405, -57.559788, -9.666678]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quemas2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_quemas2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quemas2015`).
[^metadata]: Metadatos de geonode:quemas2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quemas2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quemas2015/datapackage.json`).
