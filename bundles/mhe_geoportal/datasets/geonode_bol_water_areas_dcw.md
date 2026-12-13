---
type: "Dataset"
title: "BOL_water_areas_dcw"
description: "Capa vectorial geonode:BOL_water_areas_dcw de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_areas_dcw/metadata.json"
    title: "Metadatos de geonode:BOL_water_areas_dcw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_areas_dcw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BOL_water_areas_dcw"
    alt_label:
      - "geonode:BOL_water_areas_dcw"
      - "geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 297001
      sha256: "3818b55ec1b082f32b7f4936b4b410cf6fb76f17024338e86db7080dc677a1db"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 911468
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 142308
      sha256: "f0970830279ce5162d646bd25a6f24beb41425b37421457d27bb95a6be4ea15c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_areas_dcw/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_areas_dcw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_areas_dcw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.416664, -22.818134, -57.522385, -9.675005]
---

# BOL_water_areas_dcw

Capa vectorial geonode:BOL_water_areas_dcw de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:BOL_water_areas_dcw`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 652
- **Extensión WGS84:** `[-69.416664, -22.818134, -57.522385, -9.675005]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_areas_dcw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_water_areas_dcw`).
[^metadata]: Metadatos de geonode:BOL_water_areas_dcw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_areas_dcw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_water_areas_dcw/datapackage.json`).
