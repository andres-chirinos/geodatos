---
type: "Dataset"
title: "puestes_abc_2012"
description: "Capa vectorial geonode:puestes_abc_2012 de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puestes_abc_2012/metadata.json"
    title: "Metadatos de geonode:puestes_abc_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puestes_abc_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "puestes_abc_2012"
    alt_label:
      - "geonode:puestes_abc_2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62264
      sha256: "f15c29d3f3704d27c91664d40dd1d24e887f6deaae05c59cdab0abcc17faf794"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 298922
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56502
      sha256: "29ee9bb042d7874d143979b58a6c0e14f0c2d7df0ff3b0242fc4e83e5f0fba47"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puestes_abc_2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puestes_abc_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puestes_abc_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321333, -22.726172, -58.431194, -10.962194]
---

# puestes_abc_2012

Capa vectorial geonode:puestes_abc_2012 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:puestes_abc_2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 776
- **Extensión WGS84:** `[-69.321333, -22.726172, -58.431194, -10.962194]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puestes_abc_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puestes_abc_2012`).
[^metadata]: Metadatos de geonode:puestes_abc_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puestes_abc_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puestes_abc_2012/datapackage.json`).
