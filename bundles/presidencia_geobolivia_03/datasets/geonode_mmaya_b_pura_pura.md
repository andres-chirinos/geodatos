---
type: "Dataset"
title: "Bosquecillo de Pura Pura - GAM La Paz"
description: "Información geográfica del Bosquecillo de Pura Pura, declarada como Bosque Permanente de Protección al área forestal, ubicado en la ciudad de La Paz mediante el Decreto Supremo Nº 22927 del 11 de octubre de 1990. Tiene el objeto de conservar y proteger el área declarada como patrimonio natural pais…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_b_pura_pura/metadata.json"
    title: "Metadatos de geonode:mmaya_b_pura_pura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_b_pura_pura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bosquecillo de Pura Pura - GAM La Paz"
    alt_label:
      - "geonode:mmaya_b_pura_pura"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12610
      sha256: "eb019c0bbfbf71dbe2041f5c39be4699a64db574c0e1a966d8433e6441cec780"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21453
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21637
      sha256: "ffb831dccfaa2834e054147346e838620112db3c5feac335c83ac0529bf7a33f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_b_pura_pura/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_b_pura_pura/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_b_pura_pura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166675, -16.488161, -68.151101, -16.46432]
---

# Bosquecillo de Pura Pura - GAM La Paz

Información geográfica del Bosquecillo de Pura Pura, declarada como Bosque Permanente de Protección al área forestal, ubicado en la ciudad de La Paz mediante el Decreto Supremo Nº 22927 del 11 de octubre de 1990. Tiene el objeto de conservar y proteger el área declarada como patrimonio natural paisajístico del municipio de La Paz.

## Ficha técnica

- **Capa original:** `geonode:mmaya_b_pura_pura`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.166675, -16.488161, -68.151101, -16.46432]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_b_pura_pura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_b_pura_pura`).
[^metadata]: Metadatos de geonode:mmaya_b_pura_pura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_b_pura_pura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_b_pura_pura/datapackage.json`).
