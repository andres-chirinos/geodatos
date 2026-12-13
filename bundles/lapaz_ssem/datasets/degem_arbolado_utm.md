---
type: "Dataset"
title: "arbolado_utm"
description: "Capa vectorial DEGEM:arbolado_utm de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_arbolado_utm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_arbolado_utm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado_utm/metadata.json"
    title: "Metadatos de DEGEM:arbolado_utm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado_utm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "arbolado_utm"
    alt_label:
      - "DEGEM:arbolado_utm"
      - "geodatosbolivia_lapaz_ssem_degem_arbolado_utm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_arbolado_utm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7005066
      sha256: "aa0ab16ef2e32485cee76ece3664da08c617faada19983fce9d1aa4631c566d3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_arbolado_utm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 261231571
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_arbolado_utm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71802
      sha256: "85a4f3494143603c43ff53cb90d6b35f87918ae545c6daaf7966d6054b149a88"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado_utm/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado_utm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado_utm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169856, -16.611688, 3.515199, 6.007487]
---

# arbolado_utm

Capa vectorial DEGEM:arbolado_utm de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:arbolado_utm`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_arbolado_utm`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_arbolado_utm)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 69433
- **Extensión WGS84:** `[-68.169856, -16.611688, 3.515199, 6.007487]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado_utm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_arbolado_utm) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_arbolado_utm`).
[^metadata]: Metadatos de DEGEM:arbolado_utm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado_utm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado_utm/datapackage.json`).
