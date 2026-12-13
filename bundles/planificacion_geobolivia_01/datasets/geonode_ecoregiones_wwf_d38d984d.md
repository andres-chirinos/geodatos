---
type: "Dataset"
title: "Ecorregiones de Bolivia - WWF (2001)"
description: "Información geoespaical del conjunto de ecorregiones de Bolivia definidas por la WWF como áreas extensas de tierra o agua que contienen un conjunto geográficamente distintivo de comunidades naturales que comparten la gran mayoría de sus especies y dinámicas ecológicas, comparten condiciones medioam…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_wwf_d38d984d/metadata.json"
    title: "Metadatos de geonode:ecoregiones_wwf_d38d984d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_wwf_d38d984d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ecorregiones de Bolivia - WWF (2001)"
    alt_label:
      - "geonode:ecoregiones_wwf_d38d984d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1034865
      sha256: "18605b444c61a04e8eb371b6c7d32797cdd330b07eddb9baad1f5ae0376bdf25"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2668770
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 277189
      sha256: "2c00bf93b13c58770ddb68861594b79ba679f82c8d9183a4632a6320110a31cc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_wwf_d38d984d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_wwf_d38d984d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_wwf_d38d984d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643287, -22.90294, -57.452974, -9.665809]
---

# Ecorregiones de Bolivia - WWF (2001)

Información geoespaical del conjunto de ecorregiones de Bolivia definidas por la WWF como áreas extensas de tierra o agua que contienen un conjunto geográficamente distintivo de comunidades naturales que comparten la gran mayoría de sus especies y dinámicas ecológicas, comparten condiciones medioambientales similares e interactúan ecológicamante de manera determinante para su subsistencia a largo plazo. Elaborado por la World Wide Fund for Nature (WWF) en el año 2001.

## Ficha técnica

- **Capa original:** `geonode:ecoregiones_wwf_d38d984d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-69.643287, -22.90294, -57.452974, -9.665809]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_wwf_d38d984d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_wwf_d38d984d`).
[^metadata]: Metadatos de geonode:ecoregiones_wwf_d38d984d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_wwf_d38d984d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_wwf_d38d984d/datapackage.json`).
