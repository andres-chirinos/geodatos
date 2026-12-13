---
type: "Dataset"
title: "Límites referenciales de cantones Bolivia"
description: "Información geoespacial de los límites referenciales de cantones en todo el territorio nacional, información que proviene de la delimitación realizada por la Ex Comisión Interinstitucional de Límites (Ex COMLIT), por los años 1997."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cantones_geo_3021e06d/metadata.json"
    title: "Metadatos de geonode:cantones_geo_3021e06d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cantones_geo_3021e06d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites referenciales de cantones Bolivia"
    alt_label:
      - "geonode:cantones_geo_3021e06d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5610751
      sha256: "d2b0bf46a148f162d780e8332d2ebe80b25916eeab487c03e5542bcafce76ec4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19218774
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1359998
      sha256: "45e75c85192d7e749ce2aeefe2ca5644e25aecab91f24a7f6215522e0693fe78"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cantones_geo_3021e06d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cantones_geo_3021e06d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cantones_geo_3021e06d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64651, -22.90998, -57.455756, -9.671478]
---

# Límites referenciales de cantones Bolivia

Información geoespacial de los límites referenciales de cantones en todo el territorio nacional, información que proviene de la delimitación realizada por la Ex Comisión Interinstitucional de Límites (Ex COMLIT), por los años 1997.

## Ficha técnica

- **Capa original:** `geonode:cantones_geo_3021e06d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1434
- **Extensión WGS84:** `[-69.64651, -22.90998, -57.455756, -9.671478]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cantones_geo_3021e06d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cantones_geo_3021e06d`).
[^metadata]: Metadatos de geonode:cantones_geo_3021e06d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cantones_geo_3021e06d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cantones_geo_3021e06d/datapackage.json`).
