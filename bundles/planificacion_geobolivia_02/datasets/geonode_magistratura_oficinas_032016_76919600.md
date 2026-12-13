---
type: "Dataset"
title: "Localización geográfica de oficinas judiciales (2016)"
description: "Información geoespacial de la ubicación de otras oficinas judiciales a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_oficinas_032016_76919600/metadata.json"
    title: "Metadatos de geonode:magistratura_oficinas_032016_76919600 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_oficinas_032016_76919600/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización geográfica de oficinas judiciales (2016)"
    alt_label:
      - "geonode:magistratura_oficinas_032016_76919600"
      - "geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12051
      sha256: "a61ced3e7db15d9560c320bbdfb3856a737a005e5a0b6177185c4cb2a2df844f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84720
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21193
      sha256: "18799c13c4569ed4e19487e086948367bc45862e36ad52ad7f7d977e4ec394fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_oficinas_032016_76919600/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_oficinas_032016_76919600/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_oficinas_032016_76919600/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.759801, -22.73604, -57.802162, -11.022039]
---

# Localización geográfica de oficinas judiciales (2016)

Información geoespacial de la ubicación de otras oficinas judiciales a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016.

## Ficha técnica

- **Capa original:** `geonode:magistratura_oficinas_032016_76919600`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 183
- **Extensión WGS84:** `[-68.759801, -22.73604, -57.802162, -11.022039]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_oficinas_032016_76919600/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_oficinas_032016_76919600`).
[^metadata]: Metadatos de geonode:magistratura_oficinas_032016_76919600 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_oficinas_032016_76919600/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_oficinas_032016_76919600/datapackage.json`).
