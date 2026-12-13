---
type: "Dataset"
title: "LineaKilpani"
description: "Capa vectorial geonode:LineaKilpani de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineakilpani"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineakilpani)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineakilpani/metadata.json"
    title: "Metadatos de geonode:LineaKilpani en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineakilpani/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LineaKilpani"
    alt_label:
      - "geonode:LineaKilpani"
      - "geodatosbolivia_mhe_geoportal_geonode_lineakilpani"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineakilpani/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 170375
      sha256: "72b83f8f1bb467871226e096bc4badcb74dd3d34c515f4f09a5d3ea951f92616"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineakilpani/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1057413
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineakilpani/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 166893
      sha256: "d07b93c24c5082e58c3d4e64e4359b3891e33b1fb83708e2ee4e40e3e62681bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineakilpani/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineakilpani/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineakilpani/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.24014, -20.4526, -66.14375, -19.35916]
---

# LineaKilpani

Capa vectorial geonode:LineaKilpani de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LineaKilpani`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lineakilpani`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineakilpani)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3978
- **Extensión WGS84:** `[-67.24014, -20.4526, -66.14375, -19.35916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineakilpani/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineakilpani) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineakilpani`).
[^metadata]: Metadatos de geonode:LineaKilpani en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineakilpani/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineakilpani/datapackage.json`).
