---
type: "Dataset"
title: "Mapa de amenaza de sequía meteorológica"
description: "Este mapa muestra la ocurrencia de sequías meteorológicas en un periodo de retorno de 30 años, combinando la aridez de las regiones climáticas con la probabilidad de ocurrencia de sequías, en base a datos meteorológicos, identificando áreas de mayor afectación y otras de menor ocurrencia. Publicado…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_sequia_sinsaat2000/metadata.json"
    title: "Metadatos de geonode:ucr_amenaza_sequia_sinsaat2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_sequia_sinsaat2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenaza de sequía meteorológica"
    alt_label:
      - "geonode:ucr_amenaza_sequia_sinsaat2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 192590
      sha256: "46ef789d7d19bf632e91c8160a7e632e92b1b2e53744432c85f72459587d1d03"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 363210
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72421
      sha256: "fb7968368db842c5d1ba1400efa0de8c7fbb9eb009ae6e7f0fc217190f323c92"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_sequia_sinsaat2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_sequia_sinsaat2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_sequia_sinsaat2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.646198, -22.90476, -57.455267, -9.67262]
---

# Mapa de amenaza de sequía meteorológica

Este mapa muestra la ocurrencia de sequías meteorológicas en un periodo de retorno de 30 años, combinando la aridez de las regiones climáticas con la probabilidad de ocurrencia de sequías, en base a datos meteorológicos, identificando áreas de mayor afectación y otras de menor ocurrencia. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos del Sistema Nacional de Seguridad Alimentaria Alerta Temprana - SINSAAT del año 2002 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_amenaza_sequia_sinsaat2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.646198, -22.90476, -57.455267, -9.67262]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_sequia_sinsaat2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_sequia_sinsaat2000`).
[^metadata]: Metadatos de geonode:ucr_amenaza_sequia_sinsaat2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_sequia_sinsaat2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_sequia_sinsaat2000/datapackage.json`).
