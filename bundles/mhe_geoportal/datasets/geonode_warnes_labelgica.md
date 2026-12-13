---
type: "Dataset"
title: "WARNES_LABELGICA"
description: "Capa vectorial geonode:WARNES_LABELGICA de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_labelgica/metadata.json"
    title: "Metadatos de geonode:WARNES_LABELGICA en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_labelgica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "WARNES_LABELGICA"
    alt_label:
      - "geonode:WARNES_LABELGICA"
      - "geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6331
      sha256: "1b3f62325eb7f85084bc59ad3da7db14323ef99e95eedfcc8cee67a3ead6093c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20649
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25626
      sha256: "ec0533ecdb80517318f8e200e921e4e626db87ea4b56194ebcc12d7dabfc5af4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_labelgica/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_labelgica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_labelgica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.281732, -17.574533, -63.147498, -17.526705]
---

# WARNES_LABELGICA

Capa vectorial geonode:WARNES_LABELGICA de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:WARNES_LABELGICA`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-63.281732, -17.574533, -63.147498, -17.526705]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_labelgica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_warnes_labelgica`).
[^metadata]: Metadatos de geonode:WARNES_LABELGICA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_labelgica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_labelgica/datapackage.json`).
