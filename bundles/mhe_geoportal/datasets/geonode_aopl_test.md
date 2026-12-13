---
type: "Dataset"
title: "Actividad Obra Proyecto"
description: "Capa vectorial geonode:aopl_test de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_aopl_test"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_aopl_test)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_aopl_test/metadata.json"
    title: "Metadatos de geonode:aopl_test en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_aopl_test/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Actividad Obra Proyecto"
    alt_label:
      - "geonode:aopl_test"
      - "geodatosbolivia_mhe_geoportal_geonode_aopl_test"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_aopl_test/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1594
      sha256: "ed7b52208cf05927728ac03bb988ab9f426c86d7aa0cf728ee1b23e8e96081a9"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_aopl_test/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 411
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_aopl_test/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "7fbdc749a1e809c6daf4bb22462badcd49a4dc2a2710a062ad83229c7e84d5ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_aopl_test/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_aopl_test/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_aopl_test/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.88715, -20.583262, -63.88715, -20.583262]
---

# Actividad Obra Proyecto

Capa vectorial geonode:aopl_test de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:aopl_test`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_aopl_test`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_aopl_test)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.88715, -20.583262, -63.88715, -20.583262]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_aopl_test/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_aopl_test) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_aopl_test`).
[^metadata]: Metadatos de geonode:aopl_test en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_aopl_test/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_aopl_test/datapackage.json`).
