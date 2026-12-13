---
type: "Dataset"
title: "Ríos principales de Bolivia (2003)"
description: "Información geoespacial de la distribución y características de los principales afluentes del territorio nacional. Elaborado y digitalizado en el año 2003, en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a mapas de presición de la carta nacional a escala 1:250.0…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poly_250000_fc454346/metadata.json"
    title: "Metadatos de geonode:rios_poly_250000_fc454346 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poly_250000_fc454346/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos principales de Bolivia (2003)"
    alt_label:
      - "geonode:rios_poly_250000_fc454346"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29643191
      sha256: "d6115fc1f380858118139aad94ad624c83249776e04740203b3da4544c289eba"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 79523550
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1557595
      sha256: "16ae375610d84814508b63ca9e31852e2f1941048cad700a5717254035efade5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poly_250000_fc454346/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poly_250000_fc454346/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poly_250000_fc454346/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.583592, -22.878003, -57.452173, -9.652698]
---

# Ríos principales de Bolivia (2003)

Información geoespacial de la distribución y características de los principales afluentes del territorio nacional. Elaborado y digitalizado en el año 2003, en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a mapas de presición de la carta nacional a escala 1:250.000.

## Ficha técnica

- **Capa original:** `geonode:rios_poly_250000_fc454346`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:900913`
- **Número de entidades:** 784
- **Extensión WGS84:** `[-69.583592, -22.878003, -57.452173, -9.652698]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poly_250000_fc454346/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_poly_250000_fc454346`).
[^metadata]: Metadatos de geonode:rios_poly_250000_fc454346 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poly_250000_fc454346/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_poly_250000_fc454346/datapackage.json`).
