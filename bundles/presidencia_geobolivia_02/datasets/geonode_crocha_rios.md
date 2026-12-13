---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Ríos a escala 50.000_ Bolivia"
description: "El mapa muestra la red de ríos que conforman la Cuenca del Río Rocha ha escala 1:50.000, el río discurre por los valles centrales del Departamento de Cochabamba, nace en la cordillera de los Andes, al este de la ciudad de Sacaba y cruza la ciudad de Cochabamba, concluye con el río Arque a un altura…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_rios/metadata.json"
    title: "Metadatos de geonode:crocha_rios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_rios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Ríos a escala 50.000_ Bolivia"
    alt_label:
      - "geonode:crocha_rios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6325048
      sha256: "bca23ed2d1128bfe0e6072b22bc8f670e943468eb2388d6bc1927a94561a340e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26822489
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1131346
      sha256: "b8023eb1c42af6db0f81bbcefb892f0e622372b76c90170488c6bd1f9009796d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_rios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_rios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_rios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.527561, -17.862122, -65.576739, -17.233868]
---

# Plan Director Cuenca Río Rocha - Ríos a escala 50.000_ Bolivia

El mapa muestra la red de ríos que conforman la Cuenca del Río Rocha ha escala 1:50.000, el río discurre por los valles centrales del Departamento de Cochabamba, nace en la cordillera de los Andes, al este de la ciudad de Sacaba y cruza la ciudad de Cochabamba, concluye con el río Arque a un altura de 2.350 m.s.n.m y forman el río Caine, tiene una longitud aproximada de 115 Km, esta información es parte del Plan Director de Cuenca, dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_rios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1854
- **Extensión WGS84:** `[-66.527561, -17.862122, -65.576739, -17.233868]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_rios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_rios`).
[^metadata]: Metadatos de geonode:crocha_rios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_rios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_rios/datapackage.json`).
