---
type: "Dataset"
title: "Área Protegida \"Capachos\" D-3 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Capachos\" D-3, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, sus particularidades y riquezas medioambientales, culturales, con una clase de turismo sustentable."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_capachos/metadata.json"
    title: "Metadatos de geonode:mmaya_capachos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_capachos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Capachos\" D-3 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_capachos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2558
      sha256: "b311dfe62f2ee8856087ce5ea36306ad812cad8573f9678051f51ef3050871f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 735
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16870
      sha256: "2133bffee80e741d5f3983c7276e6d9e682844d38cc5fc11099e03460abb7158"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_capachos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_capachos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_capachos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.051364, -17.893309, -67.039493, -17.88474]
---

# Área Protegida "Capachos" D-3 - GAM Oruro

Información Geográfica del Área Protegida "Capachos" D-3, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, sus particularidades y riquezas medioambientales, culturales, con una clase de turismo sustentable.

## Ficha técnica

- **Capa original:** `geonode:mmaya_capachos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.051364, -17.893309, -67.039493, -17.88474]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_capachos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_capachos`).
[^metadata]: Metadatos de geonode:mmaya_capachos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_capachos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_capachos/datapackage.json`).
