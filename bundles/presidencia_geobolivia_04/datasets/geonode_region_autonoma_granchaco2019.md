---
type: "Dataset"
title: "Región del Gran Chaco Tarijeño_ Bolivia 2019"
description: "El mapa muestra la localización de la Región del Gran Chaco Tarijeño con su capital es la ciudad de Yacuiba, esta constituida por todos los habitantes de la jurisdicción de los municipios de Yacuiba, Caraparí, Villa Montes y las Naciones y Pueblos Indígena Originario Campesinos Guaraní, Weenhayek.…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_autonoma_granchaco2019/metadata.json"
    title: "Metadatos de geonode:region_autonoma_granchaco2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_autonoma_granchaco2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Región del Gran Chaco Tarijeño_ Bolivia 2019"
    alt_label:
      - "geonode:region_autonoma_granchaco2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65236
      sha256: "20074cabd90693be59e61134375014323061db50d25379bd305eb412bb496d71"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 118990
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46106
      sha256: "780df05b1f5986e3fcf9895a0ab91020ead5eb60bec2ac41e93a4bc779045c77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_autonoma_granchaco2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_autonoma_granchaco2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_autonoma_granchaco2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.31928, -22.336825, -62.260665, -20.992515]
---

# Región del Gran Chaco Tarijeño_ Bolivia 2019

El mapa muestra la localización de la Región del Gran Chaco Tarijeño con su capital es la ciudad de Yacuiba, esta constituida por todos los habitantes de la jurisdicción de los municipios de Yacuiba, Caraparí, Villa Montes y las Naciones y Pueblos Indígena Originario Campesinos Guaraní, Weenhayek. Accedió a la Autonomía Regional mediante el Referéndum Autonómico de fecha 6 de diciembre de 2009, dentro de la unidad indivisible e indisoluble del departamento de Tarija y del Estado Plurinacional de Bolivia. Dato obtenido del Órgano Electoral Plurinacional de Bolivia a fecha 17 de julio del presente.

## Ficha técnica

- **Capa original:** `geonode:region_autonoma_granchaco2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.31928, -22.336825, -62.260665, -20.992515]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_autonoma_granchaco2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_region_autonoma_granchaco2019`).
[^metadata]: Metadatos de geonode:region_autonoma_granchaco2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_autonoma_granchaco2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_region_autonoma_granchaco2019/datapackage.json`).
