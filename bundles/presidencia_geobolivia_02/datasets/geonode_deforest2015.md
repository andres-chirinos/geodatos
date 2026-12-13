---
type: "Dataset"
title: "Deforestación del 2011 al 2015 Bolivia - ABT, 2016"
description: "El mapa muestra la superficie deforestada Legal e Ilegal de los periodos 2011-2015, a nivel municipal y nivel predial de los departamentos con mayor cobertura boscosa. Metodología empleada explicada en las respectivas leyendas explicativas de cada año e informes técnicos."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_deforest2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_deforest2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest2015/metadata.json"
    title: "Metadatos de geonode:deforest2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforestación del 2011 al 2015 Bolivia - ABT, 2016"
    alt_label:
      - "geonode:deforest2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_deforest2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_deforest2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 63062850
      sha256: "bf4febb1a6945a8ed1f67e6e14588c18b370be224c77511a9390a666e15928b8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_deforest2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 188488012
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_deforest2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25361776
      sha256: "03b9cd22d911c217fddff9cf0fa64a7f5c928108f0af0ec3f950aaa5e58456ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.571932, -22.873626, -57.540309, -9.696863]
---

# Deforestación del 2011 al 2015 Bolivia - ABT, 2016

El mapa muestra la superficie deforestada Legal e Ilegal de los periodos 2011-2015, a nivel municipal y nivel predial de los departamentos con mayor cobertura boscosa. Metodología empleada explicada en las respectivas leyendas explicativas de cada año e informes técnicos.

## Ficha técnica

- **Capa original:** `geonode:deforest2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_deforest2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_deforest2015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 92159
- **Extensión WGS84:** `[-69.571932, -22.873626, -57.540309, -9.696863]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_deforest2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_deforest2015`).
[^metadata]: Metadatos de geonode:deforest2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest2015/datapackage.json`).
