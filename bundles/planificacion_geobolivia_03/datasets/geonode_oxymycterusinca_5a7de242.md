---
type: "Dataset"
title: "Oxymycterusinca"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oxymycterusinca_5a7de242/metadata.json"
    title: "Metadatos de geonode:oxymycterusinca_5a7de242 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oxymycterusinca_5a7de242/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oxymycterusinca"
    alt_label:
      - "geonode:oxymycterusinca_5a7de242"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1158106
      sha256: "9e9a39dc4fddba426e83ec40be9c23d31ca4b6761a4e16bbb8bd829653fe720b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32608497
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2208529
      sha256: "77c5007511b7d84ce30a76e36358891e289cd639e8139d7423e4615c50efc72c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oxymycterusinca_5a7de242/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oxymycterusinca_5a7de242/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oxymycterusinca_5a7de242/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.141661, -19.816665, -63.216661, -2.066664]
---

# Oxymycterusinca

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:oxymycterusinca_5a7de242`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38724
- **Extensión WGS84:** `[-80.141661, -19.816665, -63.216661, -2.066664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oxymycterusinca_5a7de242/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oxymycterusinca_5a7de242`).
[^metadata]: Metadatos de geonode:oxymycterusinca_5a7de242 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oxymycterusinca_5a7de242/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oxymycterusinca_5a7de242/datapackage.json`).
