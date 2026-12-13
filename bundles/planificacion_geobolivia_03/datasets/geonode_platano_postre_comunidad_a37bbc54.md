---
type: "Dataset"
title: "Platano postre comunidad"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_postre_comunidad_a37bbc54/metadata.json"
    title: "Metadatos de geonode:platano_postre_comunidad_a37bbc54 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_postre_comunidad_a37bbc54/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Platano postre comunidad"
    alt_label:
      - "geonode:platano_postre_comunidad_a37bbc54"
      - "geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 385994
      sha256: "6a104e4d33991587ab9126fdec7685b87b5645483d443efe3a2d844169e2ceb2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2443024
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 344540
      sha256: "e9f3cbd7cf703fb8598ca71f27c8f92bcdae7bc09ad5cbb01689115f24d0ed3f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_postre_comunidad_a37bbc54/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_postre_comunidad_a37bbc54/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_postre_comunidad_a37bbc54/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5525, -22.671675, -57.766159, -9.817984]
---

# Platano postre comunidad

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:platano_postre_comunidad_a37bbc54`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4375
- **Extensión WGS84:** `[-69.5525, -22.671675, -57.766159, -9.817984]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_postre_comunidad_a37bbc54/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_platano_postre_comunidad_a37bbc54`).
[^metadata]: Metadatos de geonode:platano_postre_comunidad_a37bbc54 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_postre_comunidad_a37bbc54/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_postre_comunidad_a37bbc54/datapackage.json`).
