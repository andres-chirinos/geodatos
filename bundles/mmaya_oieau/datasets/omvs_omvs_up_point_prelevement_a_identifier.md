---
type: "Dataset"
title: "OMVS_UP_Point de prise d'eau de surface a identifier"
description: "Capa vectorial omvs:OMVS_UP_point_prelevement_a_identifier de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_point_prelevement_a_identifier/metadata.json"
    title: "Metadatos de omvs:OMVS_UP_point_prelevement_a_identifier en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_point_prelevement_a_identifier/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_UP_Point de prise d'eau de surface a identifier"
    alt_label:
      - "omvs:OMVS_UP_point_prelevement_a_identifier"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11714
      sha256: "45a087012dcba1978895d7068387a3fab0bcf99bcd862da3dade292b757c2179"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 75302
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23061
      sha256: "fbdb74e0419670601f3d8f0cc5624b53228064f5b6f2e4c6a2f8e37897c1c827"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_point_prelevement_a_identifier/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_point_prelevement_a_identifier/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_point_prelevement_a_identifier/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.414938, 10.479449, -10.429558, 16.8125]
---

# OMVS_UP_Point de prise d'eau de surface a identifier

Capa vectorial omvs:OMVS_UP_point_prelevement_a_identifier de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_UP_point_prelevement_a_identifier`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 84
- **Extensión WGS84:** `[-16.414938, 10.479449, -10.429558, 16.8125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_point_prelevement_a_identifier/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_point_prelevement_a_identifier`).
[^metadata]: Metadatos de omvs:OMVS_UP_point_prelevement_a_identifier en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_point_prelevement_a_identifier/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_point_prelevement_a_identifier/datapackage.json`).
