---
type: "Dataset"
title: "Proyectos_ejecucion"
description: "Capa vectorial geonode:Proyectos_ejecucion de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_ejecucion/metadata.json"
    title: "Metadatos de geonode:Proyectos_ejecucion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_ejecucion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos_ejecucion"
    alt_label:
      - "geonode:Proyectos_ejecucion"
      - "geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4483
      sha256: "45c33d0bad8b64385cd280f063be36dd07fbadc0ede62d6f2055c28e332841d4"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3809
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21385
      sha256: "5fa630e32b6aafad3915b6bd0cc26016e91e48e3209bd3df5bba2770c28f97ce"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_ejecucion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_ejecucion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_ejecucion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.758728, -22.4301, -63.130089, -16.74246]
---

# Proyectos_ejecucion

Capa vectorial geonode:Proyectos_ejecucion de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Proyectos_ejecucion`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-67.758728, -22.4301, -63.130089, -16.74246]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_ejecucion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_ejecucion`).
[^metadata]: Metadatos de geonode:Proyectos_ejecucion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_ejecucion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_ejecucion/datapackage.json`).
