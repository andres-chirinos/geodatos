---
type: "Dataset"
title: "Ríos Principales de Bolivia"
description: "Información geoespacial de los principales afluentes de agua superficial en el territorio Boliviano, nos muestra los principales cursos de agua que se encuentran en cada región y algunos de ellos llegan a servir como divisoria de limites internacionales, esto nos ayuda a conocer la mayor donde se e…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poligono_22a0e7c9/metadata.json"
    title: "Metadatos de geonode:rios_poligono_22a0e7c9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poligono_22a0e7c9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos Principales de Bolivia"
    alt_label:
      - "geonode:rios_poligono_22a0e7c9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 908797
      sha256: "e582e4d879cc35853c3ae52835dce64227545de48f8df239bc20b85d50d971b4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2005278
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 198684
      sha256: "59066bb1f6b4bfae220305d5168cecb83cbe837e6587b9ae68b459fb81e4f8de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poligono_22a0e7c9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poligono_22a0e7c9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poligono_22a0e7c9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.631143, -22.935994, -57.674864, -9.664261]
---

# Ríos Principales de Bolivia

Información geoespacial de los principales afluentes de agua superficial en el territorio Boliviano, nos muestra los principales cursos de agua que se encuentran en cada región y algunos de ellos llegan a servir como divisoria de limites internacionales, esto nos ayuda a conocer la mayor donde se encuentra la mayor cantidad de recursos hídricos en Bolivia, dicha información fue elaborada por el Sistema Único Nacional de Información de la Tierra (SUNIT)

## Ficha técnica

- **Capa original:** `geonode:rios_poligono_22a0e7c9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 179
- **Extensión WGS84:** `[-69.631143, -22.935994, -57.674864, -9.664261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poligono_22a0e7c9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_poligono_22a0e7c9`).
[^metadata]: Metadatos de geonode:rios_poligono_22a0e7c9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poligono_22a0e7c9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poligono_22a0e7c9/datapackage.json`).
