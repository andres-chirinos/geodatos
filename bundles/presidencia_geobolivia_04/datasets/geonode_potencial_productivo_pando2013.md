---
type: "Dataset"
title: "Potencialidades Productivas Departamento de Pando_ Bolivia"
description: "El mapa muestra las potencialidades productivas del departamento de Pando, que son: Cultivos Agrícolas, Ganadería, Pastoreo, Forestal Maderable y No Maderable, Piscícola, Protección y Vida Silvestre, Turismo, Zona Urbana. Elaborado por el Ministerio de Desarrollo Productivo y Economía Plural, a tra…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_productivo_pando2013/metadata.json"
    title: "Metadatos de geonode:potencial_productivo_pando2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_productivo_pando2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Potencialidades Productivas Departamento de Pando_ Bolivia"
    alt_label:
      - "geonode:potencial_productivo_pando2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30177715
      sha256: "bc7cea249a89b20c8bedea9ff334febb954a882a2d31ca50ccda7e30f8084159"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59187810
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6499976
      sha256: "589a591dc933d7575dccc6bc7032240241f0caaa0d8e3e2ca0fc2fcc5b420ac3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_productivo_pando2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_productivo_pando2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_productivo_pando2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575683, -12.500926, -65.28752, -9.669758]
---

# Potencialidades Productivas Departamento de Pando_ Bolivia

El mapa muestra las potencialidades productivas del departamento de Pando, que son: Cultivos Agrícolas, Ganadería, Pastoreo, Forestal Maderable y No Maderable, Piscícola, Protección y Vida Silvestre, Turismo, Zona Urbana. Elaborado por el Ministerio de Desarrollo Productivo y Economía Plural, a través de la Unidad de Análisis Productivo (UDAPRO) y el Sistema de Información Territorial de Apoyo a la Producción (SITAP) a escala 1:100000 en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:potencial_productivo_pando2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-69.575683, -12.500926, -65.28752, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_productivo_pando2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_productivo_pando2013`).
[^metadata]: Metadatos de geonode:potencial_productivo_pando2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_productivo_pando2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_productivo_pando2013/datapackage.json`).
