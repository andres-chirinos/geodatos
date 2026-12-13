---
type: "Dataset"
title: "Bosque Amazónico de Manejo Integral Puerto Rico - GAM Puerto Rico"
description: "Información geográfica del Bosque Amazónico de Manejo Integral Puerto Rico - GAM Puerto Rico, creado mediante Ley Municipal Autonómica Nº 160/2020 de fecha 11 de noviembre de 2020, ubicado en el municipio de Puerto Rico del departamento de Pando."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_puertorico/metadata.json"
    title: "Metadatos de geonode:mmaya_bami_puertorico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_puertorico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bosque Amazónico de Manejo Integral Puerto Rico - GAM Puerto Rico"
    alt_label:
      - "geonode:mmaya_bami_puertorico"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17997
      sha256: "6bd292063d4b6fa821115812e158cd0e0b5013e775e35e98d66dfaff1a76c793"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44507
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27036
      sha256: "3c3ce08482a26e8048f01ec9e7504d95e338ea128fdafd44b600f46bba6505fb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_puertorico/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_puertorico/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_puertorico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.59284, -11.392185, -66.995341, -10.969898]
---

# Bosque Amazónico de Manejo Integral Puerto Rico - GAM Puerto Rico

Información geográfica del Bosque Amazónico de Manejo Integral Puerto Rico - GAM Puerto Rico, creado mediante Ley Municipal Autonómica Nº 160/2020 de fecha 11 de noviembre de 2020, ubicado en el municipio de Puerto Rico del departamento de Pando.

## Ficha técnica

- **Capa original:** `geonode:mmaya_bami_puertorico`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.59284, -11.392185, -66.995341, -10.969898]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_puertorico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_puertorico`).
[^metadata]: Metadatos de geonode:mmaya_bami_puertorico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_puertorico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_puertorico/datapackage.json`).
