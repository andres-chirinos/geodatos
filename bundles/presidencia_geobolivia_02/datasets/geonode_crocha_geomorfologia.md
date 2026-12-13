---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Geomorfología_ Bolivia"
description: "El mapa muestra la geomorfología de la Cuenca del Río Rocha que se halla en el departamento de Cochabamba a escala 1:50.000, la cuenca se ubica en la Cordillera Oriental, los paisajes son: Serranías, Morrenas, Colinas, Abanicos Aluviales, Escarpes, Laderas, Llanura Aluvial y Lacustre. Información d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geomorfologia/metadata.json"
    title: "Metadatos de geonode:crocha_geomorfologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geomorfologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Geomorfología_ Bolivia"
    alt_label:
      - "geonode:crocha_geomorfologia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1622350
      sha256: "dec5f907726a12102727de4e54f40464fc0c6dc3c045dd46add42b4ffa1dc139"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6329066
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 946995
      sha256: "866033163c52e6833d7995c54fbc03b9ec785c1b0275a53fa2fddc0735b9affc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geomorfologia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geomorfologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geomorfologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.535933, -17.869933, -65.581183, -17.231558]
---

# Plan Director Cuenca Río Rocha - Geomorfología_ Bolivia

El mapa muestra la geomorfología de la Cuenca del Río Rocha que se halla en el departamento de Cochabamba a escala 1:50.000, la cuenca se ubica en la Cordillera Oriental, los paisajes son: Serranías, Morrenas, Colinas, Abanicos Aluviales, Escarpes, Laderas, Llanura Aluvial y Lacustre. Información del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_geomorfologia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3030
- **Extensión WGS84:** `[-66.535933, -17.869933, -65.581183, -17.231558]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geomorfologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geomorfologia`).
[^metadata]: Metadatos de geonode:crocha_geomorfologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geomorfologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geomorfologia/datapackage.json`).
