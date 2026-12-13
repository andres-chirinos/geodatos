---
type: "Dataset"
title: "Puertos de Categoría Internacional al Océano Atlántico, Bolivia 2018"
description: "El mapa muestra los tres (3) puertos internacionales: Jennefer, Aguirre y Gravetal ubicados sobre el Canal Tamengo, en el extremo Este de Bolivia, en el departamento de Santa Cruz y en la provincia Germán Busch, en la cabecera de la hidrovía Paraguay – Paraná, que permitirá constituir el primer sis…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_puerto_atlantico2018/metadata.json"
    title: "Metadatos de geonode:bolivia_puerto_atlantico2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_puerto_atlantico2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puertos de Categoría Internacional al Océano Atlántico, Bolivia 2018"
    alt_label:
      - "geonode:bolivia_puerto_atlantico2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2241
      sha256: "ef37cb539ebbf8a90861395bf012ed2bb189a7ad5ca68c694732a6e4d4893c5c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1102
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17186
      sha256: "374f432e0603d979cb6a6e7b0c1a247f4b580d888b4f8e5a305d31a4fa3e0370"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_puerto_atlantico2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_puerto_atlantico2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_puerto_atlantico2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.73501, -19.014182, -57.700304, -18.985563]
---

# Puertos de Categoría Internacional al Océano Atlántico, Bolivia 2018

El mapa muestra los tres (3) puertos internacionales: Jennefer, Aguirre y Gravetal ubicados sobre el Canal Tamengo, en el extremo Este de Bolivia, en el departamento de Santa Cruz y en la provincia Germán Busch, en la cabecera de la hidrovía Paraguay – Paraná, que permitirá constituir el primer sistema portuario para acceder con soberanía al océano Atlántico y bajar los costos de movimiento de carga y el tiempo de viaje de la mercancía de importación y exportación. La hidrovía está formada por los ríos Paraguay, Paraná y Uruguay, a los que tiene acceso Bolivia, que desembocan al puerto Palmira (Uruguay) a través de Puerto Cáceres (Brasil), ambos sobre el océano Atlántico, los tres puertos bolivianos tienen una capacidad de mover hasta 5 millones de toneladas al año, este sistema portuario boliviano incrementará de manera exponencial el comercio exterior a corto plazo. Información obtenida de la Cámara de Industria, Comercio, Servicios y Turismo de Santa Cruz (CAINCO) el 30 de octubre del 2018.

## Ficha técnica

- **Capa original:** `geonode:bolivia_puerto_atlantico2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-57.73501, -19.014182, -57.700304, -18.985563]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_puerto_atlantico2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_puerto_atlantico2018`).
[^metadata]: Metadatos de geonode:bolivia_puerto_atlantico2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_puerto_atlantico2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_puerto_atlantico2018/datapackage.json`).
