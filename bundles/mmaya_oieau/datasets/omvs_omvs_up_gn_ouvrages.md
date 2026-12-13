---
type: "Dataset"
title: "OMVS_UP_GN_ouvrages"
description: "Capa vectorial omvs:OMVS_UP_GN_ouvrages de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_gn_ouvrages/metadata.json"
    title: "Metadatos de omvs:OMVS_UP_GN_ouvrages en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_gn_ouvrages/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_UP_GN_ouvrages"
    alt_label:
      - "omvs:OMVS_UP_GN_ouvrages"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 47592
      sha256: "51246849093b2397b11b236810998bcf889507c7769a5471c393fc3d6085e5a2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 374380
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49101
      sha256: "90cf0fd6e7b8b88660df9028e8e73e24f7a79fa4de4bb01d4a0e2ed3f8bffd59"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_gn_ouvrages/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_gn_ouvrages/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_gn_ouvrages/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-12.316667, 10.379722, -8.928056, 12.334722]
---

# OMVS_UP_GN_ouvrages

Capa vectorial omvs:OMVS_UP_GN_ouvrages de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_UP_GN_ouvrages`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 813
- **Extensión WGS84:** `[-12.316667, 10.379722, -8.928056, 12.334722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_gn_ouvrages/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_gn_ouvrages`).
[^metadata]: Metadatos de omvs:OMVS_UP_GN_ouvrages en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_gn_ouvrages/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_gn_ouvrages/datapackage.json`).
