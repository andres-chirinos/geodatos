---
type: "Dataset"
title: "Layer 4toorden hidrográfica"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_hidro_63d397c3/metadata.json"
    title: "Metadatos de geonode:layer_4toorden_hidro_63d397c3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_hidro_63d397c3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Layer 4toorden hidrográfica"
    alt_label:
      - "geonode:layer_4toorden_hidro_63d397c3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5471
      sha256: "bca1369afc89759f747c674f1837b1cc619199b7424a07f10de3c2a29942b2ef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8461
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20393
      sha256: "435330a370d5f4d63fc20c1847707a58aa43e176fefb835cb648b2c642b43876"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_hidro_63d397c3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_hidro_63d397c3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_hidro_63d397c3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.1536, -21.4347, -57.5072, -10.3886]
---

# Layer 4toorden hidrográfica

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_4toorden_hidro_63d397c3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.1536, -21.4347, -57.5072, -10.3886]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_hidro_63d397c3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_4toorden_hidro_63d397c3`).
[^metadata]: Metadatos de geonode:layer_4toorden_hidro_63d397c3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_hidro_63d397c3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_4toorden_hidro_63d397c3/datapackage.json`).
