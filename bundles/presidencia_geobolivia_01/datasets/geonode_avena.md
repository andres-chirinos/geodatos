---
type: "Dataset"
title: "Producción de Avena en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de los Yungas Chapare, Valles Cerrados, Altiplano Norte y Altiplano Central. El área con mayor producción se ubica en el Altiplano Norte, municipios circundantes al lago Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_avena"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_avena)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avena/metadata.json"
    title: "Metadatos de geonode:avena en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avena/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Avena en el Departamento de La Paz"
    alt_label:
      - "geonode:avena"
      - "geodatosbolivia_presidencia_geobolivia_geonode_avena"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_avena/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1084580
      sha256: "62fc66eea926f10169c379731cfc446f8e68cc77403269582e6c47917ca713fa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_avena/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2440616
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_avena/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 201591
      sha256: "0a6c76a26a86d70d8c674b1f61dd4bd8eddbdc53ff2210be1eeab760cd50ecd5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avena/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avena/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avena/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -14.497991]
---

# Producción de Avena en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de los Yungas Chapare, Valles Cerrados, Altiplano Norte y Altiplano Central. El área con mayor producción se ubica en el Altiplano Norte, municipios circundantes al lago Titicaca.

## Ficha técnica

- **Capa original:** `geonode:avena`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_avena`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_avena)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avena/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_avena) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_avena`).
[^metadata]: Metadatos de geonode:avena en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avena/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avena/datapackage.json`).
