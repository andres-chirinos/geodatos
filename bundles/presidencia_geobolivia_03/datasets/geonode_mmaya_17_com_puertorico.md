---
type: "Dataset"
title: "Comunidades del ANMI Puerto Rico - GAM Puerto Rico"
description: "Información geográfica (puntos) de las comunidades que se encuentran al interior del Área Natural de Manejo Integrado \"Bosque Amazónico de Manejo Integral Puerto Rico\"."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_17_com_puertorico/metadata.json"
    title: "Metadatos de geonode:mmaya_17_com_puertorico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_17_com_puertorico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades del ANMI Puerto Rico - GAM Puerto Rico"
    alt_label:
      - "geonode:mmaya_17_com_puertorico"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5305
      sha256: "b0b4360d1b1414c4adb2dc90e2724a52ef3d5a6167eec61e038f07eb59c2b889"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10500
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20019
      sha256: "dfa6319e267d617a64ccb050c80a8cb96625d8237af3bf7659f690bad4a3fd58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_17_com_puertorico/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_17_com_puertorico/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_17_com_puertorico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.484707, -11.30752, -67.017909, -11.033099]
---

# Comunidades del ANMI Puerto Rico - GAM Puerto Rico

Información geográfica (puntos) de las comunidades que se encuentran al interior del Área Natural de Manejo Integrado "Bosque Amazónico de Manejo Integral Puerto Rico".

## Ficha técnica

- **Capa original:** `geonode:mmaya_17_com_puertorico`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-67.484707, -11.30752, -67.017909, -11.033099]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_17_com_puertorico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_17_com_puertorico`).
[^metadata]: Metadatos de geonode:mmaya_17_com_puertorico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_17_com_puertorico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_17_com_puertorico/datapackage.json`).
