---
type: "Dataset"
title: "Areas_Dispersas"
description: "Capa vectorial geonode:Areas_Dispersas de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_areas_dispersas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_areas_dispersas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_dispersas/metadata.json"
    title: "Metadatos de geonode:Areas_Dispersas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_dispersas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas_Dispersas"
    alt_label:
      - "geonode:Areas_Dispersas"
      - "geodatosbolivia_mhe_geoportal_geonode_areas_dispersas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_areas_dispersas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 682970
      sha256: "d70d2b5277941682ffe2dbf6534b9b5b57099431b234e98840330b3a4f56d6ba"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_areas_dispersas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5771118
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_areas_dispersas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 362386
      sha256: "cf31aecc6d695fcfbf8ec0cd82fa8d17b135e2a4cc0f531f617921bcf698ef7a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_dispersas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_dispersas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_dispersas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.63812, -22.25286, -65.54038, -18.85742]
---

# Areas_Dispersas

Capa vectorial geonode:Areas_Dispersas de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Areas_Dispersas`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_areas_dispersas`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_areas_dispersas)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23344
- **Extensión WGS84:** `[-68.63812, -22.25286, -65.54038, -18.85742]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_dispersas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_areas_dispersas) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_areas_dispersas`).
[^metadata]: Metadatos de geonode:Areas_Dispersas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_dispersas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_areas_dispersas/datapackage.json`).
