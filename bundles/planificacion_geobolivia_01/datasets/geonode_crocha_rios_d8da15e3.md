---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - ríos a escala 50.000, Bolivia"
description: "Información geoespacial de la red de ríos que conforman la Cuenca del Río Rocha ha escala 1:50.000, el río discurre por los valles centrales del Departamento de Cochabamba, nace en la cordillera de los Andes, al este de la ciudad de Sacaba y cruza la ciudad de Cochabamba, concluye con el río Arque…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_rios_d8da15e3/metadata.json"
    title: "Metadatos de geonode:crocha_rios_d8da15e3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_rios_d8da15e3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - ríos a escala 50.000, Bolivia"
    alt_label:
      - "geonode:crocha_rios_d8da15e3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5886552
      sha256: "1a6b30bcf9ca7a2fb3d1639b2abb2173774d3ef03c4503dd5c9c6dd6c7148aac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26849192
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1131346
      sha256: "b8023eb1c42af6db0f81bbcefb892f0e622372b76c90170488c6bd1f9009796d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_rios_d8da15e3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_rios_d8da15e3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_rios_d8da15e3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.527561, -17.862122, -65.576739, -17.233868]
---

# Plan Director Cuenca Río Rocha - ríos a escala 50.000, Bolivia

Información geoespacial de la red de ríos que conforman la Cuenca del Río Rocha ha escala 1:50.000, el río discurre por los valles centrales del Departamento de Cochabamba, nace en la cordillera de los Andes, al este de la ciudad de Sacaba y cruza la ciudad de Cochabamba, concluye con el río Arque a un altura de 2.350 m.s.n.m y forman el río Caine, tiene una longitud aproximada de 115 Km, esta información es parte del Plan Director de Cuenca, dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_rios_d8da15e3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1854
- **Extensión WGS84:** `[-66.527561, -17.862122, -65.576739, -17.233868]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_rios_d8da15e3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_rios_d8da15e3`).
[^metadata]: Metadatos de geonode:crocha_rios_d8da15e3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_rios_d8da15e3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_rios_d8da15e3/datapackage.json`).
