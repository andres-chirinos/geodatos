---
type: "Dataset"
title: "Hogares_Extencion_Redes"
description: "Capa vectorial geonode:Hogares_Extencion_Redes de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_hogares_extencion_redes/metadata.json"
    title: "Metadatos de geonode:Hogares_Extencion_Redes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_hogares_extencion_redes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hogares_Extencion_Redes"
    alt_label:
      - "geonode:Hogares_Extencion_Redes"
      - "geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7380495
      sha256: "a649a6b9699d747378c72c1b8325b2ae42727ad08ab266caec191122ac86042c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39750489
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1904553
      sha256: "4f3c9dcc22059657d51835f8cc8f0f29c2186602f3b4a5833baa43310c477643"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_hogares_extencion_redes/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_hogares_extencion_redes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_hogares_extencion_redes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.59862, -22.850689, -57.728, -10.422169]
---

# Hogares_Extencion_Redes

Capa vectorial geonode:Hogares_Extencion_Redes de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Hogares_Extencion_Redes`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 165429
- **Extensión WGS84:** `[-69.59862, -22.850689, -57.728, -10.422169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_hogares_extencion_redes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_hogares_extencion_redes`).
[^metadata]: Metadatos de geonode:Hogares_Extencion_Redes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_hogares_extencion_redes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_hogares_extencion_redes/datapackage.json`).
